"""install.sh: puts the kit in <home>/solnest/higgsfield-kit without the git link, writes
the launcher, keeps the member's own files on a second run, and refuses to overwrite
something that is not this kit. scripts/install-catalog.mjs copies the bundled skill into
<home>/.claude/skills. Offline: it installs from this copy of the repo, or from a local
archive. Every run uses a throwaway HOME."""
import os
import pathlib
import shutil
import subprocess
import tarfile
import tempfile
import unittest

REPO = pathlib.Path(__file__).resolve().parent.parent
BASH = shutil.which("bash")
NODE = shutil.which("node")
FAKE_ENV = "SOME_KEY=fake_test_" + "0" * 24 + "\n"   # made up, never a real key
SKIP = {".git", ".cache", "node_modules", "bin", ".update-backup", ".pytest_cache", "__pycache__", ".env"}


@unittest.skipUnless(BASH, "needs bash")
class InstallTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.home = pathlib.Path(self.tmp.name) / "home"
        self.home.mkdir()
        self.dest = self.home / "solnest" / "higgsfield-kit"

    def run_install(self, script=None, stdin=None, **extra):
        env = dict(os.environ, HOME=str(self.home), **extra)
        env.pop("HIGGSFIELD_KIT_SKILLS_DIR", None)   # the real rule: the skill lives under HOME
        args = [BASH, str(script)] if script else [BASH]
        return subprocess.run(args, env=env, capture_output=True, text=True, timeout=300,
                              stdin=stdin or subprocess.DEVNULL, cwd=self.tmp.name)

    def test_installs_and_a_second_run_keeps_member_files(self):
        r = self.run_install(REPO / "install.sh")
        self.assertEqual(r.returncode, 0 if NODE else 4, r.stdout + r.stderr)
        self.assertIn("[ok] files", r.stdout)
        for rel in ("kit.json", "VERSION", "CLAUDE.md", "bin/py", "scripts/update.py", "scripts/register.mjs",
                    "scripts/solnest_autoupdate.py", "scripts/scoreboard.mjs", "connectors/higgsfield.md",
                    "skills/solnest-higgsfield-catalog/SKILL.md"):
            self.assertTrue((self.dest / rel).is_file(), rel)
        self.assertFalse((self.dest / ".git").exists())       # the updater refuses a git checkout
        self.assertFalse((self.dest / ".env").exists())       # this kit has no keys
        self.assertFalse((self.home / ".claude").exists())    # the installer installs no skill by itself
        self.assertEqual((self.dest / "VERSION").read_text(), (REPO / "VERSION").read_text())
        h = subprocess.run([str(self.dest / "bin" / "py"), str(self.dest / "scripts" / "update.py"), "--after"],
                           capture_output=True, text=True, timeout=120)
        self.assertEqual(h.returncode, 0, h.stdout + h.stderr)
        if NODE:
            self.assertIn("[ok] scoreboard", r.stdout)

        (self.dest / ".env").write_text(FAKE_ENV, encoding="utf-8")
        (self.dest / ".cache").mkdir()
        (self.dest / ".cache" / "live-ok").write_text("x|2026-01-01\n", encoding="utf-8")
        (self.dest / "my-notes.md").write_text("mine\n", encoding="utf-8")
        r = self.run_install(REPO / "install.sh")
        self.assertEqual(r.returncode, 0 if NODE else 4, r.stdout + r.stderr)
        self.assertEqual((self.dest / ".env").read_text(), FAKE_ENV)
        self.assertEqual((self.dest / ".cache" / "live-ok").read_text(), "x|2026-01-01\n")
        self.assertEqual((self.dest / "my-notes.md").read_text(), "mine\n")

        # repair from inside the installed copy: nothing is copied over itself
        r = self.run_install(self.dest / "install.sh")
        self.assertEqual(r.returncode, 0 if NODE else 4, r.stdout + r.stderr)
        self.assertIn("already here", r.stdout)
        self.assertEqual((self.dest / ".env").read_text(), FAKE_ENV)

    def test_a_source_copy_with_keys_never_leaks_them_into_the_install(self):
        src = pathlib.Path(self.tmp.name) / "clone"
        shutil.copytree(REPO, src, ignore=lambda d, names: [n for n in names if n in SKIP])
        (src / ".env").write_text("SOME_KEY=someone_elses_fake\n", encoding="utf-8")
        (src / ".git").mkdir()
        (src / ".cache").mkdir()
        (src / ".cache" / "live-ok").write_text("x|y\n", encoding="utf-8")
        r = self.run_install(src / "install.sh")
        self.assertEqual(r.returncode, 0 if NODE else 4, r.stdout + r.stderr)
        self.assertTrue((self.dest / "kit.json").is_file())
        for rel in (".env", ".git", ".cache"):
            self.assertFalse((self.dest / rel).exists(), rel)

    def test_piped_install_from_an_archive(self):
        """The `curl ... | bash` path: no local repo, the kit comes from an archive."""
        archive = pathlib.Path(self.tmp.name) / "main.tar.gz"
        with tarfile.open(archive, "w:gz") as tar:
            tar.add(REPO, "solnest-higgsfield-kit-main",
                    filter=lambda t: None if set(pathlib.PurePosixPath(t.name).parts) & SKIP else t)
        with open(REPO / "install.sh", "rb") as script:
            r = self.run_install(stdin=script, HIGGSFIELD_KIT_ARCHIVE_URL=archive.as_uri())
        self.assertEqual(r.returncode, 0 if NODE else 4, r.stdout + r.stderr)
        self.assertIn("downloading the kit", r.stdout)
        self.assertTrue((self.dest / "kit.json").is_file())
        self.assertTrue((self.dest / "bin" / "py").is_file())
        self.assertEqual((self.dest / "VERSION").read_text(), (REPO / "VERSION").read_text())

    def test_refuses_a_different_kit_and_a_git_checkout(self):
        self.dest.mkdir(parents=True)
        (self.dest / "kit.json").write_text('{"kit": "something-else"}\n', encoding="utf-8")
        r = self.run_install(REPO / "install.sh")
        self.assertEqual(r.returncode, 3, r.stdout + r.stderr)
        self.assertEqual((self.dest / "kit.json").read_text(), '{"kit": "something-else"}\n')
        self.assertFalse((self.dest / "scripts").exists())
        (self.dest / "kit.json").unlink()
        (self.dest / ".git").mkdir()
        r = self.run_install(REPO / "install.sh")
        self.assertEqual(r.returncode, 3, r.stdout + r.stderr)
        self.assertFalse((self.dest / "scripts").exists())

    @unittest.skipUnless(NODE, "needs node")
    def test_catalog_skill_installs_into_the_home_skills_folder_and_a_repair_refreshes_it(self):
        r = self.run_install(REPO / "install.sh")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home))
        node = lambda *a: subprocess.run([NODE, str(self.dest / "scripts" / a[0]), *a[1:]], env=env,  # noqa: E731
                                         capture_output=True, text=True, timeout=120, cwd=str(self.dest))
        skill = self.home / ".claude" / "skills" / "solnest-higgsfield-catalog"
        p = node("install-catalog.mjs")
        self.assertIn("INSTALLED", p.stdout, p.stdout + p.stderr)
        for rel in ("SKILL.md", "references/model-catalog-full.md", "scripts/build_catalog.py"):
            self.assertEqual((skill / rel).read_bytes(), (REPO / "skills" / skill.name / rel).read_bytes(), rel)
        self.assertIn("ALREADY_INSTALLED", node("install-catalog.mjs").stdout)
        self.assertIn("1 of 1 skills found", node("scoreboard.mjs", "catalog").stdout)

        # an old installed copy plus the member's own note: a repair brings it in line, keeps the note
        (skill / "SKILL.md").write_text("an older skill\n", encoding="utf-8")
        (skill / "my-note.md").write_text("mine\n", encoding="utf-8")
        r = self.run_install(self.dest / "install.sh")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual((skill / "SKILL.md").read_bytes(), (REPO / "skills" / skill.name / "SKILL.md").read_bytes())
        self.assertEqual((skill / "my-note.md").read_text(), "mine\n")

        self.assertIn("REMOVED", node("install-catalog.mjs", "--remove").stdout)
        self.assertFalse(skill.exists())


if __name__ == "__main__":
    unittest.main()
