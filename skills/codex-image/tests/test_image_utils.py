"""Offline regression tests: never launch Codex or consume image quota."""
import io
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from image_utils import frame_image, load_preset, quota_exhausted, quota_window_expired, validate_png, write_circle_preview
from codex_image import build_prompt, load_style, main


class PresetTests(unittest.TestCase):
    def setUp(self):
        self.presets = Path(__file__).resolve().parents[1] / "presets.json"

    def test_preset_selection(self):
        self.assertEqual(load_preset("hero", self.presets)["aspect"], "16:9")
        self.assertIn("negative space", load_preset("hero", self.presets)["brief"])

    def test_unknown_preset_fails(self):
        with self.assertRaisesRegex(ValueError, "Unknown preset"):
            load_preset("does-not-exist", self.presets)

    def test_bad_json_fails(self):
        with tempfile.TemporaryDirectory() as temp:
            p = Path(temp) / "presets.json"
            p.write_text("{nope", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Cannot load presets"):
                load_preset("hero", p)


class StyleTests(unittest.TestCase):
    def test_style_body_excludes_header_comments(self):
        body = load_style("halftone-classical")
        self.assertIn("halftone", body)
        self.assertIn("#2040D0", body)
        self.assertIn("cream #F0E6C8", body)
        self.assertFalse(any(line.startswith("#") for line in body.splitlines()))
        self.assertNotIn("Suggested --aspect", body)
        self.assertNotIn("Visual reference", body)
        self.assertNotIn("Alim Joldaspayev", body)

    def test_unknown_style_lists_available_styles(self):
        with self.assertRaisesRegex(ValueError, "Unknown style.*Available:.*halftone-classical"):
            load_style("does-not-exist")


class CliTests(unittest.TestCase):
    def test_list_styles_needs_no_output_codex_login_quota_or_pillow(self):
        output = io.StringIO()
        with patch.object(sys, "argv", ["codex_image.py", "--list-styles"]), \
                redirect_stdout(output), \
                patch("codex_image.shutil.which") as codex_lookup, \
                patch("codex_image.subprocess.run") as subprocess_run, \
                patch("codex_image.latest_rate_limits") as rate_limits, \
                patch("codex_image._require_pillow") as require_pillow:
            main()
        self.assertIn("halftone-classical", output.getvalue())
        self.assertIn("Two-tone classical halftone", output.getvalue())
        codex_lookup.assert_not_called()
        subprocess_run.assert_not_called()
        rate_limits.assert_not_called()
        require_pillow.assert_not_called()

    def test_help_mentions_style_options(self):
        output = io.StringIO()
        with patch.object(sys, "argv", ["codex_image.py", "--help"]), \
                redirect_stdout(output), self.assertRaises(SystemExit) as caught:
            main()
        self.assertEqual(caught.exception.code, 0)
        self.assertIn("--style NAME", output.getvalue())
        self.assertIn("--list-styles", output.getvalue())

    def test_invalid_style_fails_before_codex_lookup(self):
        errors = io.StringIO()
        with patch.object(sys, "argv", ["codex_image.py", "--style", "does-not-exist"]), \
                redirect_stderr(errors), \
                patch("codex_image.shutil.which") as codex_lookup, \
                patch("codex_image.subprocess.run") as subprocess_run, \
                self.assertRaises(SystemExit) as caught:
            main()
        self.assertEqual(caught.exception.code, 2)
        self.assertIn("Unknown style", errors.getvalue())
        self.assertIn("Available: halftone-classical", errors.getvalue())
        codex_lookup.assert_not_called()
        subprocess_run.assert_not_called()


class QuotaTests(unittest.TestCase):
    def test_expired_full_snapshot_never_blocks(self):
        limits = {"rate_limit_reached_type": "primary", "primary": {"used_percent": 100, "resets_at": 100}}
        self.assertFalse(quota_exhausted(limits, now=101))
        self.assertTrue(quota_window_expired(limits["primary"], now=101))

    def test_active_full_snapshot_blocks(self):
        self.assertTrue(quota_exhausted({"primary": {"used_percent": 100, "resets_at": 200}}, now=101))

    def test_old_limit_flag_without_window_does_not_block(self):
        self.assertFalse(quota_exhausted({"rate_limit_reached_type": "primary"}, now=101))

    def test_secondary_window_is_checked(self):
        limits = {"primary": {"used_percent": 2, "resets_at": 200}, "secondary": {"used_percent": 100, "resets_at": 300}}
        self.assertTrue(quota_exhausted(limits, now=101))


class ImageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.p = Path(self.temp.name) / "test.png"

    def test_validate_png_and_aspect(self):
        Image.new("RGB", (100, 100), "red").save(self.p)
        self.assertEqual(validate_png(self.p, "1:1"), (100, 100))
        with self.assertRaisesRegex(ValueError, "Aspect mismatch"):
            validate_png(self.p, "16:9")

    def test_reject_invalid_png(self):
        self.p.write_bytes(b"not a png")
        with self.assertRaises(ValueError):
            validate_png(self.p)

    def test_reject_fake_transparency(self):
        Image.new("RGBA", (100, 100), (255, 255, 255, 255)).save(self.p)
        with self.assertRaisesRegex(ValueError, "every pixel is opaque"):
            validate_png(self.p, transparent=True)

    def test_transparent_png_is_accepted(self):
        Image.new("RGBA", (100, 100), (255, 255, 255, 0)).save(self.p)
        self.assertEqual(validate_png(self.p, transparent=True), (100, 100))

    def test_crop_focal_point(self):
        im = Image.new("RGB", (160, 100), "red")
        for x in range(80, 160):
            for y in range(100):
                im.putpixel((x, y), (0, 0, 255))
        im.save(self.p)
        frame_image(self.p, "1:1", "crop", focal_x=1)
        self.assertEqual(validate_png(self.p, "1:1"), (100, 100))
        with Image.open(self.p) as im:
            self.assertEqual(im.getpixel((99, 50)), (0, 0, 255, 255))

    def test_contain_preserves_whole_image(self):
        Image.new("RGB", (160, 100), "red").save(self.p)
        frame_image(self.p, "1:1", "contain", pad_color="#ffffff")
        self.assertEqual(validate_png(self.p, "1:1"), (160, 160))
        with Image.open(self.p) as im:
            self.assertEqual(im.getpixel((0, 30)), (255, 0, 0, 255))
            self.assertEqual(im.getpixel((0, 0)), (255, 255, 255, 255))

    def test_blur_preserves_foreground(self):
        Image.new("RGB", (160, 100), "red").save(self.p)
        frame_image(self.p, "1:1", "blur")
        self.assertEqual(validate_png(self.p, "1:1"), (160, 160))

    def test_circle_avatar_preview_hides_corners_keeps_center(self):
        Image.new("RGBA", (100, 100), (255, 0, 0, 255)).save(self.p)
        preview = Path(self.temp.name) / "circle.png"
        write_circle_preview(self.p, preview)
        self.assertEqual(validate_png(preview, aspect="1:1", transparent=True), (100, 100))
        with Image.open(preview) as im:
            self.assertEqual(im.getpixel((0, 0))[3], 0)
            self.assertEqual(im.getpixel((50, 50)), (255, 0, 0, 255))
        # Original must not be modified when producing the preview.
        self.assertEqual(validate_png(self.p, "1:1"), (100, 100))

    def test_circle_avatar_preview_rejects_rectangle(self):
        Image.new("RGB", (160, 100), "red").save(self.p)
        with self.assertRaisesRegex(ValueError, "square"):
            write_circle_preview(self.p, Path(self.temp.name) / "circle.png")

    def test_missing_pillow_fails_clearly(self):
        with patch("image_utils._require_pillow", side_effect=ValueError("Pillow is required")):
            with self.assertRaisesRegex(ValueError, "Pillow"):
                validate_png(self.p)


class PromptTests(unittest.TestCase):
    def make_args(self, **overrides):
        values = dict(prompt="A product illustration", prompt_file=None, aspect="16:9",
                      framing="contain", crop=False, transparent=False, ref=[],
                      preset="hero", preset_config={"brief": "Reserve negative space"},
                      avatar_safe=False, style=None,
                      brand_kit_text="Primary ink #051a24")
        values.update(overrides)
        return SimpleNamespace(**values)

    def test_preset_and_brand_kit_reach_codex_prompt(self):
        prompt = build_prompt(self.make_args())
        self.assertIn("VISUAL PRESET hero", prompt)
        self.assertIn("Primary ink #051a24", prompt)
        self.assertIn("Target aspect ratio 16:9", prompt)
        self.assertIn("Keep the whole subject in frame", prompt)
        self.assertNotIn("\nSTYLE (", prompt)

    def test_style_and_preset_can_be_combined(self):
        prompt = build_prompt(self.make_args(style="halftone-classical"))
        self.assertIn("VISUAL PRESET hero", prompt)
        self.assertIn("STYLE (halftone-classical", prompt)
        self.assertIn("keep the brief's subject and any palette or composition it names", prompt)
        self.assertIn(load_style("halftone-classical"), prompt)
        self.assertGreater(prompt.index("\nSTYLE ("), prompt.index("\nBRIEF:\n"))

    def test_style_does_not_need_preset(self):
        prompt = build_prompt(self.make_args(style="halftone-classical",
                                             preset=None, preset_config=None))
        self.assertIn("STYLE (halftone-classical", prompt)
        self.assertIn("#2040D0", prompt)
        self.assertNotIn("VISUAL PRESET", prompt)

    def test_args_without_style_remain_supported(self):
        args = self.make_args()
        del args.style
        prompt = build_prompt(args)
        self.assertIn("VISUAL PRESET hero", prompt)
        self.assertNotIn("\nSTYLE (", prompt)

    def test_crop_adds_safe_margin_guidance(self):
        prompt = build_prompt(self.make_args(framing="crop", aspect="9:16"))
        self.assertIn("IMPORTANT FRAMING", prompt)

    def test_avatar_safe_prompt_includes_circle_crop_and_thumbnail(self):
        prompt = build_prompt(self.make_args(preset="mascot",
                                             preset_config={"brief": "Mascot"},
                                             aspect="1:1", avatar_safe=True))
        self.assertIn("INSTAGRAM CIRCULAR PROFILE AVATAR", prompt)
        self.assertIn("central 60 percent", prompt)
        self.assertIn("48 px", prompt)

    def test_brief_does_not_need_preset(self):
        prompt = build_prompt(self.make_args(preset=None, preset_config=None,
                                             brand_kit_text="", framing=None))
        self.assertIn("A product illustration", prompt)
        self.assertNotIn("VISUAL PRESET", prompt)


if __name__ == "__main__":
    unittest.main()
