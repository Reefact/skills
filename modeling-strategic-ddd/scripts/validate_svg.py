#!/usr/bin/env python3
"""Check portable SVG and strategic DDD metadata; not a visual or domain proof."""
import argparse
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

NS = "{http://www.w3.org/2000/svg}"
DIAGRAMS = {"domain-message-flow", "context-map", "bounded-context-canvas", "core-domain-chart"}
SECTIONS = set("name purpose strategic-classification domain-roles inbound-communication ubiquitous-language business-decisions outbound-communication assumptions verification-metrics open-questions".split())

def check(path):
    errors = []
    def require(condition, message):
        if not condition:
            errors.append(message)
    try:
        raw = Path(path).read_text(encoding="utf-8")
        if re.search(r"<!\s*(DOCTYPE|ENTITY)", raw, re.I):
            return ["DOCTYPE or ENTITY not allowed"]
        root = ET.fromstring(raw)
    except (OSError, UnicodeError, ET.ParseError) as exc:
        return [str(exc)]
    require(root.tag == NS + "svg", "root must be SVG")
    try:
        import math
        v = [float(x) for x in re.split(r"[ ,]+", root.get("viewBox", "").strip())]
        require(len(v) == 4 and all(math.isfinite(x) for x in v) and min(v[2:]) > 0, "positive finite viewBox required")
    except ValueError:
        errors.append("invalid viewBox")
    for tag in ("title", "desc", "metadata"):
        element = root.find(NS + tag)
        require(element is not None and bool("".join(element.itertext()).strip()), "missing " + tag)
    diagram = root.get("data-diagram")
    require(diagram in DIAGRAMS, "unknown data-diagram")
    require(bool(root.get("data-ds")), "missing data-ds")
    ids = set()
    refs = []
    by_role = {}
    for e in root.iter():
        tag = e.tag.split("}")[-1]
        require(e.tag.startswith(NS) and tag not in {"script", "foreignObject", "image", "iframe", "a", "animate", "set", "animateTransform"}, "disallowed element: " + tag)
        if e.get("id"):
            require(e.get("id") not in ids, "duplicate id " + e.get("id"))
            ids.add(e.get("id"))
        by_role.setdefault(e.get("data-role"), []).append(e)
        for k, val in e.attrib.items():
            local = k.split("}")[-1]
            require(not local.lower().startswith("on"), "event attribute not allowed")
            if local == "href":
                require(val.startswith("#"), "external href")
                if val.startswith("#"):
                    refs.append(val[1:])
            if local == "style" or "url(" in val.lower():
                require(not re.search(r"@import|expression\s*\(", val, re.I), "external or executable CSS")
                for ref in re.findall(r"url\(\s*['\"]?([^)'\"]+)['\"]?\s*\)", val, re.I):
                    require(ref.strip().startswith("#"), "external CSS URL")
                    if ref.strip().startswith("#"):
                        refs.append(ref.strip()[1:])
        if tag == "style":
            css = "".join(e.itertext())
            require(not re.search(r"@import|expression\s*\(", css, re.I), "external or executable CSS")
            for ref in re.findall(r"url\(\s*['\"]?([^)'\"]+)['\"]?\s*\)", css, re.I):
                require(ref.strip().startswith("#"), "external CSS URL")
                if ref.strip().startswith("#"):
                    refs.append(ref.strip()[1:])
    for ref in refs:
        require(ref in ids, "unresolved local reference: " + ref)
    def role(name):
        return by_role.get(name, [])
    def visible(e):
        return any(t.tag == NS + "text" and "".join(t.itertext()).strip() for t in e.iter())
    if diagram == "domain-message-flow":
        require(bool(root.get("data-scenario")), "missing scenario")
        participants = role("participant")
        pids = [p.get("data-id") for p in participants]
        require(bool(pids) and None not in pids and len(set(pids)) == len(pids), "participant ids must be unique and nonempty")
        for p in participants:
            require(p.get("data-kind") in {"actor","context","system"} and visible(p), "participant kind/label required")
        orders = []
        messages = role("message")
        connectors = role("connector")
        for m in messages:
            order = m.get("data-order")
            kind = m.get("data-kind")
            try:
                orders.append(int(order))
            except (TypeError, ValueError):
                errors.append("invalid message order")
            require(kind in {"command","event","query"}, "invalid message kind")
            require(visible(m), "message requires visible text")
            require(all(m.get(k) in pids for k in ("data-from","data-to")), "unknown message participant")
            links = [c for c in connectors if c.get("data-order") == order]
            require(len(links) == 1 and all(links[0].get(k)==m.get(k) for k in ("data-from","data-to")), "connector mismatch at " + str(order))
            contents = [c for c in role("contents") if c in list(m.iter()) or c.get("data-order") == order]
            require(bool(contents) and all(visible(c) for c in contents), "visible contents missing at " + str(order))
            if kind == "query":
                for r in ("request","response"):
                    require(any(visible(x) and (x in list(m.iter()) or x.get("data-order")==order or any(x in list(c.iter()) for c in contents)) for x in role(r)), "query missing " + r)
        require(bool(messages) and sorted(orders)==list(range(1,len(messages)+1)), "message orders must be contiguous starting at one")
        require(len(connectors)==len(messages), "one connector per message required")
    elif diagram == "context-map":
        require(bool(role("context")), "missing context nodes")
    elif diagram == "bounded-context-canvas":
        keys = [e.get("data-section") for e in role("section")]
        require(set(keys)==SECTIONS and len(keys)==len(SECTIONS), "canvas requires all 11 distinct V5 sections")
        require(all(visible(e) for e in role("section")), "canvas sections need visible labels")
    elif diagram == "core-domain-chart":
        require({e.get("data-axis") for e in role("axis")} == {"differentiation","complexity"}, "missing chart axes")
        require({e.get("data-kind") for e in role("zone")} == {"generic","supporting","core"}, "missing chart zones")
    require("DDD Crew" in raw, "missing DDD Crew attribution")
    return errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("svg", nargs="+")
    args = parser.parse_args()
    failed = False
    for filename in args.svg:
        errors = check(filename)
        if errors:
            failed = True
            print(f"{filename}: FAIL")
            for error in errors:
                print("  " + error)
        else:
            print(f"{filename}: PASS (structural checks only)")
    return int(failed)

if __name__ == "__main__":
    sys.exit(main())
