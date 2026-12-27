import tempfile
import unittest
from pathlib import Path
from ansi_log_cleaner import clean, clean_file

class CleanTests(unittest.TestCase):
    def test_sgr_color_removed(self): self.assertEqual(clean("\x1b[31mERROR\x1b[0m!"),"ERROR!")
    def test_cursor_movement_removed(self): self.assertEqual(clean("a\x1b[2Kb"),"ab")
    def test_osc_bel_removed(self): self.assertEqual(clean("x\x1b]0;title\x07y"),"xy")
    def test_osc_st_removed(self): self.assertEqual(clean("x\x1b]8;;https://example.test\x1b\\link\x1b]8;;\x1b\\y"),"xlinky")
    def test_c1_csi_removed(self): self.assertEqual(clean("a\x9b31mred\x9b0mb"),"aredb")
    def test_c1_osc_st_removed(self): self.assertEqual(clean("x\x9d8;;https://example.test\x9clink\x9d8;;\x9cy"),"xlinky")
    def test_c1_osc_bel_removed(self): self.assertEqual(clean("x\x9d0;title\x07y"),"xy")
    def test_newlines_tabs_preserved(self): self.assertEqual(clean("a\t\nb\r\n"),"a\t\nb\r\n")
    def test_control_chars_removed(self): self.assertEqual(clean("a\x00b\x7fc"),"abc")
    def test_c1_control_removed(self): self.assertEqual(clean("a\x85b"),"ab")
    def test_unicode_preserved(self): self.assertEqual(clean("日本語 café"),"日本語 café")
    def test_malformed_escape_character_removed(self): self.assertEqual(clean("a\x1bb"),"ab")
    def test_file_conversion_keeps_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            src=Path(tmp)/"in.log"; dst=Path(tmp)/"out.txt"; src.write_text("\x1b[32mok\x1b[0m\n",encoding="utf-8"); original=src.read_bytes(); clean_file(src,dst); self.assertEqual(dst.read_text(encoding="utf-8"),"ok\n"); self.assertEqual(src.read_bytes(),original)
    def test_same_path_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"same"; p.write_text("x",encoding="utf-8")
            with self.assertRaisesRegex(ValueError,"different paths"): clean_file(p,p)

if __name__=="__main__": unittest.main()
