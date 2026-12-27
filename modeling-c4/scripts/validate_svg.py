#!/usr/bin/env python3
"""Check structural C4 SVG contract; does not grade architecture or visual geometry."""
from pathlib import Path
import math
import re
import sys
import xml.etree.ElementTree as ET

NS = "http://www.w3.org/2000/svg"
VIEWS = {"c4-context", "c4-container", "c4-component", "c4-code", "c4-landscape", "c4-dynamic", "c4-deployment"}
KINDS = {"person", "system", "container", "component", "code-element", "deployment-node", "infrastructure-node", "system-instance", "container-instance"}
BOUNDARIES = {"system", "container", "component", "deployment-node", "environment", "organization"}
URL = re.compile(r"url\(\s*([^)]*?)\s*\)", re.I)


def local(tag):
    return tag.rsplit("}", 1)[-1]


def check(path):
    errors = []
    try:
        raw = Path(path).read_text(encoding="utf-8")
        if re.search(r"<!\s*(DOCTYPE|ENTITY)\b", raw, re.I):
            return ["DTD/entity forbidden"]
        root = ET.fromstring(raw)
    except (OSError, UnicodeError, ET.ParseError) as err:
        return [f"cannot parse: {err}"]
    if root.tag != f"{{{NS}}}svg":
        errors.append("root must be SVG namespace")
    view = root.get("data-diagram")
    if view not in VIEWS:
        errors.append("unknown data-diagram")
    for field in ("data-scope", "data-ds"):
        if not root.get(field, "").strip():
            errors.append(f"missing {field}")
    if root.get("role") != "img":
        errors.append("missing role=img")
    try:
        nums = list(map(float, re.split(r"[\s,]+", root.get("viewBox", "").strip())))
        if len(nums) != 4 or not all(math.isfinite(x) for x in nums) or min(nums[2:]) <= 0:
            raise ValueError()
    except ValueError:
        errors.append("invalid positive viewBox")
    for name in ("title", "desc", "metadata"):
        item = root.find(f"{{{NS}}}{name}")
        if item is None or not "".join(item.itertext()).strip():
            errors.append(f"missing {name}")
        elif name == "metadata" and "c4model.com" not in "".join(item.itertext()):
            errors.append("missing C4 source attribution in metadata")
    seen = set(); nodes = {}; boundaries = {}; rels = []; roles = set(); refs = []
    for el in root.iter():
        kind = local(el.tag)
        if kind.lower() in {"script", "foreignobject", "image", "iframe", "a", "style", "use", "object", "animate", "set", "animatetransform", "animatemotion"}:
            errors.append(f"forbidden element: {kind}")
        for k, v in el.attrib.items():
            attr = local(k).lower()
            if attr.startswith("on"):
                errors.append(f"event handler: {attr}")
            if attr in {"href", "src"} and not v.startswith("#"):
                errors.append("external reference")
            if "@import" in v.lower() or "@font-face" in v.lower():
                errors.append("external style/font")
            for m in URL.finditer(v):
                target = m.group(1).strip("'\" ")
                if not target.startswith("#"):
                    errors.append("external URL reference")
                else:
                    refs.append(target[1:])
        eid = el.get("id")
        if eid:
            if eid in seen:
                errors.append(f"duplicate SVG id: {eid}")
            seen.add(eid)
        role = el.get("data-role")
        if role not in {"element", "boundary", "relationship"}:
            continue
        mid = el.get("data-id", "").strip()
        if not mid or mid in roles:
            errors.append(f"missing/duplicate model id: {mid}")
        roles.add(mid)
        typ = el.get("data-kind")
        if role == "element":
            nodes[mid] = el
            if typ not in KINDS:
                errors.append(f"{mid}: invalid element kind")
            for key in ("data-name", "data-description"):
                if not el.get(key, "").strip():
                    errors.append(f"{mid}: missing {key}")
            if typ in {"container","component"} and not el.get("data-technology", "").strip():
                errors.append(f"{mid}: missing technology")
            if typ in {"container-instance","system-instance"} and not el.get("data-model-id","").strip():
                errors.append(f"{mid}: missing logical model-id")
        elif role == "boundary":
            boundaries[mid] = el
            if typ not in BOUNDARIES or not el.get("data-name", "").strip():
                errors.append(f"{mid}: invalid boundary")
        else:
            rels.append(el)
    for ref in refs:
        if ref not in seen:
            errors.append(f"unresolved local reference: #{ref}")
    if not nodes or not any(local(el.tag) == "text" for el in root.iter()):
        errors.append("no model elements or editable text")
    if view in {"c4-context", "c4-landscape"} and any(e.get("data-kind") not in {"person","system"} for e in nodes.values()):
        errors.append(f"{view}: lower-level element")
    if view == "c4-context" and sum(e.get("data-focal")=="true" and e.get("data-kind")=="system" for e in nodes.values()) != 1:
        errors.append("context needs exactly one focal system (data-focal=true)")
    if view == "c4-landscape" and any(e.get("data-focal")=="true" for e in nodes.values()):
        errors.append("landscape has no focal system")
    if view in {"c4-container","c4-component"}:
        required = "system" if view=="c4-container" else "container"
        primary = "container" if view=="c4-container" else "component"
        focal = [x for x,e in boundaries.items() if e.get("data-focal")=="true"]
        if len(focal)!=1 or boundaries[focal[0]].get("data-kind")!=required:
            errors.append(f"{view}: exactly one focal {required} boundary required")
        elif not any(e.get("data-kind")==primary and e.get("data-parent")==focal[0] for e in nodes.values()):
            errors.append(f"{view}: no primary {primary} inside focal boundary")
        else:
            for mid,e in nodes.items():
                if e.get("data-parent")==focal[0] and e.get("data-kind")!=primary:
                    errors.append(f"{mid}: wrong abstraction inside focal boundary")
        allowed={"person","system","container"} if view=="c4-container" else {"person","system","container","component"}
        if any(e.get("data-kind") not in allowed for e in nodes.values()):
            errors.append(f"{view}: wrong abstraction")
        if view=="c4-component" and len(focal)==1:
            for mid,e in nodes.items():
                if e.get("data-kind")=="component" and e.get("data-parent")!=focal[0]:
                    errors.append(f"{mid}: component outside focal container")
    if view=="c4-code" and any(e.get("data-kind")!="code-element" for e in nodes.values()):
        errors.append("code view: non-code element")
    for mid,e in nodes.items():
        parent=e.get("data-parent")
        if parent and parent not in boundaries:
            errors.append(f"{mid}: unknown boundary {parent}")
    for mid,e in boundaries.items():
        parent=e.get("data-parent")
        if parent and (parent not in boundaries or parent==mid):
            errors.append(f"{mid}: invalid parent boundary")
        chain={mid}
        while parent in boundaries:
            if parent in chain:
                errors.append(f"{mid}: cyclic parent boundary");break
            chain.add(parent);parent=boundaries[parent].get("data-parent")
    for e in rels:
        mid=e.get("data-id")
        a,b=e.get("data-from"),e.get("data-to")
        if a not in nodes or b not in nodes:
            errors.append(f"{mid}: invalid relationship endpoints")
        if not e.get("data-label","").strip():
            errors.append(f"{mid}: missing relationship label")
        markers=[z for z in e.iter() if z.get("marker-start") or z.get("marker-end")]
        undirected=view=="c4-code" and e.get("data-direction")=="undirected"
        if undirected:
            if markers: errors.append(f"{mid}: undirected code relationship has arrow")
        elif not any(z.get("marker-end") for z in markers) or any(z.get("marker-start") for z in markers):
            errors.append(f"{mid}: single directed end marker required")
        if view=="c4-dynamic" and not e.get("data-order","").strip():
            errors.append(f"{mid}: missing ordered interaction")
        if a in nodes and b in nodes and nodes[a].get("data-kind")==nodes[b].get("data-kind")=="container" and not e.get("data-technology","").strip():
            errors.append(f"{mid}: missing container communication technology")
    return errors


def main(args):
    if not args:
        print("usage: validate_svg.py FILE.svg [FILE.svg ...]",file=sys.stderr);return 2
    failed=False
    for path in args:
        issues=check(path)
        print(f"{path}: {'FAIL' if issues else 'PASS (structure only)'}")
        for issue in issues: print(f"  - {issue}")
        failed |= bool(issues)
    return int(failed)

if __name__=="__main__":
    raise SystemExit(main(sys.argv[1:]))
