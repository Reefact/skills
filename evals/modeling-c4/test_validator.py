"""Regression probes for C4 SVG structure, not diagram truth."""
from pathlib import Path
import tempfile
import importlib.util
import unittest

SKILL=Path(__file__).resolve().parents[2]/"modeling-c4"
spec=importlib.util.spec_from_file_location("validate_svg",SKILL/"scripts/validate_svg.py")
validator=importlib.util.module_from_spec(spec);spec.loader.exec_module(validator)

class StructuralTests(unittest.TestCase):
    def test_probes(self):
        svg=(SKILL/"assets/context-example.svg").read_text()
        probes={
            "valid":(svg,None),
            "missing scope":(svg.replace(' data-scope="Equipment Library"',''),"missing data-scope"),
            "invalid viewbox":(svg.replace('0 0 1240 600','0 0 -1240 600'),"invalid positive viewBox"),
            "missing focal":(svg.replace(' data-focal="true"',''),"exactly one focal system"),
            "wrong level":(svg.replace('data-kind="person"','data-kind="component"'),"lower-level element"),
            "duplicate element":(svg.replace('data-id="registry"','data-id="member"'),"missing/duplicate model id"),
            "dangling endpoint":(svg.replace('data-to="library"','data-to="missing"'),"invalid relationship endpoints"),
            "missing directed marker":(svg.replace(' marker-end="url(#arrow)"','',1),"single directed end marker"),
            "empty label":(svg.replace('data-label="Requests a loan"','data-label=""'),"missing relationship label"),
            "remote image":(svg.replace('</svg>','<image href="https://example.com/image.png"/></svg>'),"forbidden element"),
            "remote style":(svg.replace('fill="#FFFFFF"','fill="url(https://example.com/palette.svg)"',1),"external URL reference"),
            "unknown marker":(svg.replace('marker-end="url(#arrow)"','marker-end="url(#missing)"',1),"unresolved local reference"),
        }
        with tempfile.TemporaryDirectory() as d:
            for name,(src,err) in probes.items():
                with self.subTest(name=name):
                    p=Path(d)/"probe.svg";p.write_text(src)
                    actual=validator.check(p)
                    if err is None: self.assertEqual(actual,[])
                    else:self.assertTrue(any(err in item for item in actual),actual)
if __name__=="__main__":unittest.main()
