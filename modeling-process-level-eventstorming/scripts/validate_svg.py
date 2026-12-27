#!/usr/bin/env python3
"""Check PLES SVG structure and metadata, not domain truth or full visual quality."""
import argparse
import math
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

NS = "{http://www.w3.org/2000/svg}"
NOTES = {"event", "command", "actor", "policy", "read-model", "constraint", "system", "hot-spot"}
LINKS = {"business", "initiation", "information", "constraint"}

def check(path):
    errors = []
    def require(ok, msg):
        if not ok:
            errors.append(msg)
    try:
        raw = Path(path).read_text(encoding="utf-8")
        if re.search(r"<!\s*(DOCTYPE|ENTITY)", raw, re.I):
            return ["DOCTYPE or ENTITY forbidden"]
        root = ET.fromstring(raw)
    except (OSError, UnicodeError, ET.ParseError) as exc:
        return [str(exc)]
    require(root.tag == NS+"svg", "SVG root required")
    try:
        v = [float(x) for x in re.split(r"[ ,]+", root.get("viewBox","").strip())]
        require(len(v)==4 and all(math.isfinite(x) for x in v) and min(v[2:])>0, "positive finite viewBox required")
    except ValueError:
        errors.append("invalid viewBox")
    for tag in ("title", "desc", "metadata"):
        x = root.find(NS+tag)
        require(x is not None and bool("".join(x.itertext()).strip()), "missing "+tag)
    require(root.get("data-diagram")=="process-level-eventstorming", "incorrect diagram type")
    require(bool(root.get("data-scenario")) and bool(root.get("data-ds")), "missing scenario or DS")
    legend = root.get("data-legend")
    require(legend in {"default","local","unreadable"}, "missing/invalid legend state")
    require("EventStorming" in raw and "Brandolini" in raw, "missing method attribution")
    ids, refs, notes, links, regions = set(), [], {}, [], []
    def has_visible(e):
        return any(x.tag==NS+"text" and "".join(x.itertext()).strip() for x in e.iter())
    for el in root.iter():
        tag = el.tag.split("}")[-1]
        require(el.tag.startswith(NS) and tag not in {"script","foreignObject","image","iframe","a","animate","animateTransform","set"}, "forbidden element "+tag)
        if el.get("id"):
            require(el.get("id") not in ids, "duplicate XML ID "+el.get("id"))
            ids.add(el.get("id"))
        for k,val in el.attrib.items():
            local = k.split("}")[-1]
            require(not local.lower().startswith("on"), "event attribute forbidden")
            if local=="href":
                require(val.startswith("#"), "external href")
                if val.startswith("#"): refs.append(val[1:])
            if local=="style" or "url(" in val.lower():
                require(not re.search(r"@import|expression\s*\(",val,re.I), "forbidden CSS")
                for ref in re.findall(r"url\(\s*['\"]?([^)'\"]+)['\"]?\s*\)",val,re.I):
                    require(ref.strip().startswith("#"), "external CSS URL")
                    if ref.strip().startswith("#"): refs.append(ref.strip()[1:])
        if tag=="style":
            css="".join(el.itertext())
            require(not re.search(r"@import|expression\s*\(",css,re.I), "forbidden CSS")
            for ref in re.findall(r"url\(\s*['\"]?([^)'\"]+)['\"]?\s*\)",css,re.I):
                require(ref.strip().startswith("#"), "external CSS URL")
                if ref.strip().startswith("#"): refs.append(ref.strip()[1:])
        role=el.get("data-role")
        if role=="note":
            note=el.get("data-id")
            require(bool(note) and note not in notes, "missing/duplicate note ID")
            require(el.get("data-kind") in NOTES and has_visible(el), "invalid note kind or missing text")
            notes[note]=el
        elif role=="connector": links.append(el)
        elif role=="perimeter": regions.append(el)
    for ref in refs: require(ref in ids, "unresolved local reference "+ref)
    require(bool(notes), "no editable notes")
    if legend=="unreadable": require(not links, "unreadable legend must not guess connector encoding")
    for el in links:
        a,b,k=el.get("data-from"),el.get("data-to"),el.get("data-kind")
        require(a in notes and b in notes and a!=b and k in LINKS, "invalid connector endpoints/type")
        if a not in notes or b not in notes: continue
        if k=="initiation":
            require(notes[a].get("data-kind")=="actor" and notes[b].get("data-kind")=="command", "initiation must be actor to command")
        if k=="information": require(notes[a].get("data-kind")=="read-model" or notes[b].get("data-kind")=="read-model", "information link missing read model")
        if k=="constraint": require(notes[a].get("data-kind")=="constraint" or notes[b].get("data-kind")=="constraint", "constraint link missing guard")
        if legend=="default":
            # Use explicit marker/dash presentation attributes on connector paths.
            shapes=[x for x in el.iter() if x.tag in {NS+"path",NS+"line",NS+"polyline"}]
            require(bool(shapes), "connector needs visible path")
            directed=k in {"initiation","business"}
            for shape in shapes:
                dash=shape.get("stroke-dasharray","none")
                require(bool(shape.get("marker-end"))==directed and not shape.get("marker-start"), "connector arrow direction/style mismatch")
                require((dash in {"","none"})==directed, "connector solid/dashed mismatch")
                if k in {"information","constraint"} and dash not in {"","none"}:
                    try:
                        vals=[float(x) for x in re.split(r"[ ,]+",dash.strip())]
                        require(bool(vals) and (vals[0]>=4 if k=="information" else vals[0]<=3), "information uses long dashes, constraint short dots")
                    except ValueError: errors.append("invalid dash pattern")
    for reg in regions:
        kind=reg.get("data-kind"); members=reg.get("data-members","").split(); label=reg.get("data-label-note")
        require(kind in {"system","candidate-bc"} and bool(members) and all(x in notes for x in members), "invalid perimeter members")
        require(label in notes and label in members, "perimeter label must belong to region")
        if label in notes:
            expected="system" if kind=="system" else "hot-spot"
            require(notes[label].get("data-kind")==expected, "incorrect perimeter label note type")
            if kind=="candidate-bc": require("?" in "".join(notes[label].itertext()), "candidate BC must remain a question")
        if legend=="default":
            shapes=[x for x in reg.iter() if x.tag==NS+"rect"]
            require(bool(shapes), "region contour required")
            if shapes:
                sh=shapes[0]; require(sh.get("fill") in {"none","transparent"}, "perimeter must be unfilled")
                try:
                    dash=float(re.split(r"[ ,]+",sh.get("stroke-dasharray","").strip())[0])
                    require(dash>=4 if kind=="system" else dash<=3,"perimeter dash style mismatch")
                except ValueError: errors.append("perimeter dash pattern required")
    return errors

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("svg",nargs="+");args=parser.parse_args();failed=False
    for name in args.svg:
        errs=check(name)
        print(f"{name}: {'FAIL' if errs else 'PASS (structure only)'}")
        for err in errs: print("  "+err)
        failed=failed or bool(errs)
    return int(failed)

if __name__=="__main__": sys.exit(main())
