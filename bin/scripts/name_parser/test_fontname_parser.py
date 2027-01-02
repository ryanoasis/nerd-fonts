import unittest

from FontnameParser import FontnameParser


class MacStyleTest(unittest.TestCase):
    def test_sloped_faces_replace_italic_only_when_requested(self):
        for name, expected in [('DejaVuSansMono-Oblique', 2),
                               ('DejaVuSansMono-BoldOblique', 3),
                               ('ServerMono-Slanted', 2)]:
            with self.subTest(name=name):
                parser = FontnameParser(name, None)
                self.assertEqual(parser.macstyle(0), expected & 1)
                parser.set_expect_no_italic(True)
                self.assertEqual(parser.macstyle(0), expected)

    def test_preserve_other_bits(self):
        parser = FontnameParser('Example-BoldItalic', None)
        self.assertEqual(parser.macstyle(4), 7)
        parser = FontnameParser('Example-Regular', None)
        self.assertEqual(parser.macstyle(7), 4)
