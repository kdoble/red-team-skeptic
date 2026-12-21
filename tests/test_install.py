"""Test README installation commands offline using synthetic release files."""

import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest


README = (Path(__file__).resolve().parents[1] / "README.md").read_text(encoding="utf-8")
INSTALL = README.split("## Install\n")[1].split("\n## ")[0]
TAG, = re.findall(r"archive/refs/tags/v([\d.]+)\.zip", INSTALL)
POWERSHELL = shutil.which("pwsh") or shutil.which("powershell")
FILES = ("LICENSE", "references/examples.md", "references/evaluation-framework.md", "SKILL.md")


def command(shell, install=INSTALL):
    block, = re.findall(r"```" + shell + r"\n(.*?)\n```", install, re.S)
    if re.search(r"(?i)\b(rm|remove-item|del|rmdir|git)\b", block):
        raise AssertionError("Archive install must not run cleanup or Git commands")
    return block


class Install(unittest.TestCase):
    def test_reject_unsafe_example_without_running_it(self):
        with self.assertRaises(AssertionError):
            command("powershell", "```powershell\ngit clone demo; Remove-Item demo/.git\n```")

    def test_archive(self):
        for shell in ("bash", "powershell"):
            self.assertIn("red-team-skeptic-" + TAG, command(shell))

    @unittest.skipUnless(shutil.which("bash") and os.name != "nt", "Requires Unix Bash")
    def test_bash(self):
        self.check_install(["bash", "--noprofile", "--norc", "-c", command("bash")])

    @unittest.skipUnless(POWERSHELL, "Requires Windows PowerShell or pwsh")
    def test_powershell(self):
        # PowerShell's automatic $HOME variable may ignore env overrides.
        body = command("powershell").replace("$HOME", "$env:TEST_HOME")
        self.check_install([POWERSHELL, "-NoProfile", "-NonInteractive", "-Command", body])

    def check_install(self, argv):
        for case in ("missing", "partial", "empty", "checkout", "new"):
            with self.subTest(case=case), tempfile.TemporaryDirectory(prefix="skill test ") as folder:
                home = Path(folder)
                env = dict(os.environ, HOME=folder, TEST_HOME=folder, GIT_CONFIG_GLOBAL=os.devnull)
                src = home / "Downloads" / ("red-team-skeptic-" + TAG)
                dest = home / ".claude" / "skills" / "red-team-skeptic"
                if case != "missing":
                    for name in FILES:
                        if case == "partial" and name == "references/examples.md":
                            continue
                        (src / name).parent.mkdir(parents=True, exist_ok=True)
                        (src / name).write_text(name, encoding="utf-8")
                    (src / "README.md").write_text("Not part of the skill")
                if case in ("empty", "checkout"):
                    dest.mkdir(parents=True)
                if case == "checkout":
                    def git(*args):
                        return subprocess.check_output(
                            ["git", "-c", "user.name=Test", "-c", "user.email=test@example.com", *args],
                            cwd=dest, env=env, stderr=subprocess.PIPE)
                    git("init", "-q")
                    (dest / "SKILL.md").write_text("local commit")
                    git("add", "SKILL.md")
                    git("commit", "-qm", "local")
                    head = git("rev-parse", "HEAD")
                    (dest / "SKILL.md").write_text("local edit")
                result = subprocess.run(argv, env=env, cwd=home, capture_output=True)
                if case == "new":
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual({p.relative_to(dest).as_posix() for p in dest.rglob("*")
                                      if p.is_file()}, set(FILES))
                    for name in FILES:
                        self.assertEqual((dest / name).read_text(), name)
                    continue
                self.assertNotEqual(result.returncode, 0, case)
                if case == "checkout":
                    self.assertEqual(git("rev-parse", "HEAD"), head)
                    self.assertEqual((dest / "SKILL.md").read_text(), "local edit")
                    self.assertEqual({p.name for p in dest.iterdir()}, {".git", "SKILL.md"})
                elif case == "empty":
                    self.assertEqual(list(dest.iterdir()), [])
                else:
                    self.assertFalse(dest.exists())
