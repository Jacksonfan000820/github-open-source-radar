"""周报净增与口径的回归测试。跑：python3 -m unittest discover -s tests -v"""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import weekly_ai_video as w  # noqa: E402


def repo(name, stars, desc="text-to-video model for generating clips", pushed="2026-12-09"):
    return {
        "repo": name, "url": f"https://github.com/{name}", "stars": stars,
        "language": "Python", "description": desc, "pushed_at": pushed,
        "created_at": "2026-11-01", "archived": False, "fork": False, "topics": [],
    }


class RelevanceTests(unittest.TestCase):
    def test_keeps_video_generation(self):
        self.assertTrue(w.is_relevant(repo("a/b", 100)))

    def test_drops_downloader(self):
        self.assertFalse(w.is_relevant(repo("yt-dlp/yt-dlp", 200000,
                                            desc="A feature-rich command-line audio/video downloader")))

    def test_drops_media_management(self):
        self.assertFalse(w.is_relevant(repo("immich-app/immich", 80000,
                                            desc="High performance self-hosted photo and video management")))

    def test_drops_archived_and_fork(self):
        r = repo("x/y", 500)
        r["archived"] = True
        self.assertFalse(w.is_relevant(r))
        r = repo("x/y", 500)
        r["fork"] = True
        self.assertFalse(w.is_relevant(r))

    def test_drops_below_threshold(self):
        self.assertFalse(w.is_relevant(repo("x/y", 5)))


class RankTests(unittest.TestCase):
    def test_delta_against_baseline(self):
        groups = {"text_to_video": [repo("a/b", 1200), repo("c/d", 300)]}
        tracked, fresh = w.rank(groups, {"a/b": 1000, "c/d": 300})
        self.assertEqual([r["repo"] for r in tracked], ["a/b"])
        self.assertEqual(tracked[0]["delta"], 200)
        self.assertEqual(fresh, [])

    def test_zero_delta_dropped(self):
        groups = {"ai_video": [repo("a/b", 1000)]}
        tracked, _ = w.rank(groups, {"a/b": 1000})
        self.assertEqual(tracked, [], "一周没动的项目不该占榜位")

    def test_unknown_repo_goes_to_fresh(self):
        groups = {"ai_video": [repo("new/repo", 800)]}
        tracked, fresh = w.rank(groups, {"old/repo": 100})
        self.assertEqual(tracked, [])
        self.assertEqual([r["repo"] for r in fresh], ["new/repo"])

    def test_dedupe_across_groups_keeps_tags(self):
        groups = {
            "text_to_video": [repo("a/b", 1000)],
            "ai_video": [repo("a/b", 1000)],
        }
        tracked, _ = w.rank(groups, {"a/b": 900})
        self.assertEqual(len(tracked), 1)
        self.assertEqual(sorted(tracked[0]["tags"]), ["ai_video", "text_to_video"])


class DeepDiveTests(unittest.TestCase):
    def test_needs_recent_push(self):
        rows = [{"repo": "a/b", "delta": 50, "pushed_at": "2020-01-01",
                 "description": "x" * 40, "stars": 900, "url": "u", "language": "Py",
                 "tags": []}]
        self.assertEqual(w.pick_deep_dive(rows), [])

    def test_needs_description(self):
        rows = [{"repo": "a/b", "delta": 50, "pushed_at": "2026-12-09",
                 "description": "short", "stars": 900, "url": "u", "language": "Py",
                 "tags": []}]
        self.assertEqual(w.pick_deep_dive(rows), [])

    def test_picks_top_n(self):
        recent = datetime.now(timezone.utc).date().isoformat()
        rows = [{"repo": f"a/{i}", "delta": 100 - i, "pushed_at": recent,
                 "description": "x" * 40, "stars": 900, "url": "u", "language": "Py",
                 "tags": []} for i in range(5)]
        self.assertEqual(len(w.pick_deep_dive(rows, 3)), 3)


class SnapshotTests(unittest.TestCase):
    def test_previous_week_ignores_current(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "weekly"
            folder.mkdir(parents=True)
            (folder / "2026-W48.json").write_text(json.dumps(
                {"groups": {"g": [repo("a/b", 100)]}}), encoding="utf-8")
            (folder / "2026-W50.json").write_text(json.dumps(
                {"groups": {"g": [repo("a/b", 300)]}}), encoding="utf-8")
            now = datetime(2026, 12, 11, tzinfo=timezone.utc)
            name, baseline = w.previous_week(Path(tmp), now)
            self.assertEqual(name, "2026-W48")
            self.assertEqual(baseline["a/b"], 100)

    def test_missing_folder_returns_none(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertIsNone(w.previous_week(Path(tmp) / "nope",
                                              datetime.now(timezone.utc)))


class RenderTests(unittest.TestCase):
    def test_first_week_says_baseline(self):
        text = w.render([], [], [], None, datetime(2026, 12, 11, tzinfo=timezone.utc))
        self.assertIn("首期只建基线", text)
        self.assertIn("2026-W50", text)

    def test_no_absolute_claims(self):
        text = w.render([], [], [], None, datetime(2026, 12, 11, tzinfo=timezone.utc))
        for word in ("必火", "稳赚", "保证"):
            self.assertNotIn(word, text)


if __name__ == "__main__":
    unittest.main()