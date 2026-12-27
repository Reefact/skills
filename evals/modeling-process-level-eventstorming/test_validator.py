"""Regression probes for portable PLES SVG structural validation."""
from pathlib import Path
import tempfile
import importlib.util
import unittest

SKILL=Path(__file__).resolve().parents[2]/"modeling-process-level-eventstorming"
spec=importlib.util.spec_from_file_location("validate_svg",SKILL/"scripts/validate_svg.py")
validator=importlib.util.module_from_spec(spec);spec.loader.exec_module(validator)

class StructuralTests(unittest.TestCase):
    def test_probes(self):
        svg=(SKILL/"assets/process-scenario.svg").read_text()
        probes={
          "valid":(svg,None),
          "wrong actor endpoint":(svg.replace('data-from="clerk" data-to="approve"','data-from="clerk" data-to="approved"'),"initiation"),
          "unknown endpoint":(svg.replace('data-to="approve"','data-to="missing"',1),"invalid connector endpoints"),
          "information arrow":(svg.replace('stroke-dasharray="8 5"/>','stroke-dasharray="8 5" marker-end="url(#arrow)"/>',1),"arrow direction"),
          "wrong constraint dash":(svg.replace('stroke-dasharray="2 5"/>','stroke-dasharray="8 5"/>',1),"constraint short dots"),
          "unknown legend with encoded arrows":(svg.replace('data-legend="default"','data-legend="unreadable"'),"unreadable legend"),
          "external image":(svg.replace("</svg>",'<image href="https://example.com/image.png"/></svg>'),"forbidden element"),
          "duplicate note":(svg.replace('data-id="issued"','data-id="approve"'),"duplicate note ID"),
          "invalid viewBox":(svg.replace("0 0 1340 690","0 0 -1340 690"),"positive finite viewBox"),
        }
        with tempfile.TemporaryDirectory() as d:
            for name,(src,err) in probes.items():
                with self.subTest(name=name):
                    p=Path(d)/"probe.svg";p.write_text(src)
                    actual=validator.check(p)
                    if err is None: self.assertEqual(actual,[])
                    else:self.assertTrue(any(err in item for item in actual),actual)
if __name__=="__main__":unittest.main()
