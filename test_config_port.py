import unittest
from config_port import parse_port


class ParsePortTests(unittest.TestCase):
    def test_typical_port(self):
        self.assertEqual(parse_port("8080"), 8080)

    def test_whitespace(self):
        self.assertEqual(parse_port(" 443 "), 443)

    def test_boundaries(self):
        self.assertEqual(parse_port("1"), 1)
        self.assertEqual(parse_port("65535"), 65535)

    def test_invalid_range(self):
        for raw in ("0", "65536", "9" * 5000):
            with self.subTest(raw=raw[:10]):
                with self.assertRaises(ValueError):
                    parse_port(raw)

    def test_invalid_format(self):
        for raw in ("", " ", "+80", "-1", "12.5", "８０", "abc", "8_080"):
            with self.subTest(raw=raw):
                with self.assertRaises(ValueError):
                    parse_port(raw)

    def test_non_string(self):
        for raw in (None, True, 8080):
            with self.assertRaises(ValueError):
                parse_port(raw)


if __name__ == "__main__":
    unittest.main()
