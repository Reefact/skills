"""Portable regression probes for the structural validator."""
import importlib.util
import pathlib
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SKILL = ROOT / "modeling-strategic-ddd"
spec = importlib.util.spec_from_file_location("validate_svg", SKILL / "scripts" / "validate_svg.py")
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)

class StructuralTests(unittest.TestCase):
    def test_examples(self):
        svg = (SKILL / "assets" / "domain-message-flow.svg").read_text(encoding="utf-8")
        cases = {
            "valid": (svg, None),
            "missing response": (svg.replace('data-role="response"', 'data-role="other"'), "query missing response"),
            "wrong endpoint": (svg.replace('data-to="catalog"', 'data-to="missing"', 1), "connector mismatch"),
            "external image": (svg.replace("</svg>", '<image href="https://example.com/image.png"/></svg>'), "disallowed element"),
            "duplicate id": (svg.replace("</svg>", '<g id="arrow"/></svg>'), "duplicate id"),
            "noncontiguous order": (svg.replace('data-order="3"', 'data-order="4"'), "message orders must be contiguous"),
            "invalid viewBox": (svg.replace("0 0 1240 720", "0 0 -1 720"), "positive finite viewBox"),
        }
        with tempfile.TemporaryDirectory() as tmp:
            for name, (source, error) in cases.items():
                with self.subTest(name=name):
                    path = pathlib.Path(tmp) / "probe.svg"
                    path.write_text(source, encoding="utf-8")
                    actual = validator.check(path)
                    if error is None:
                        self.assertEqual(actual, [])
                    else:
                        self.assertTrue(any(error in item for item in actual), actual)

if __name__ == "__main__":
    unittest.main()
