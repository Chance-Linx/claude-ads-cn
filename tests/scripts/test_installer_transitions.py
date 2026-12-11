"""Native transitions between two reviewed, hash-locked distributions."""

import csv
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parents[2]
PREVIOUS = os.environ.get("CLAUDE_ADS_PREVIOUS_DIST")
pytestmark = pytest.mark.skipif(not PREVIOUS, reason="requires the previous reviewed distribution")


def test_real_locked_transitions_and_deferred_cleanup(tmp_path, request):
    previous = Path(PREVIOUS).resolve()
    assert previous.joinpath("requirements.lock").is_file()
    roots = [tmp_path / "skills", tmp_path / "agents"]
    skill = roots[0] / "ads"
    windows = os.name == "nt"
    shell = ["pwsh", "-NoProfile", "-File"] if windows else ["bash"]
    current_shell = shell
    if windows and sys.version_info[:2] == (3, 12):
        current_shell = ["powershell.exe", "-NoProfile", "-File"]
    extension = ".ps1" if windows else ".sh"
    root_options = (
        ["-SkillDir", str(roots[0]), "-AgentDir", str(roots[1])]
        if windows else [f"--skill-dir={roots[0]}", f"--agent-dir={roots[1]}"]
    )
    manifest = roots[0] / (".claude-ads-claude.manifest" + (".json" if windows else ""))
    transaction = roots[0] / ".claude-ads-install-transaction"
    receipt = skill / "managed-runtime-receipt.json"
    venv = skill / ".venv"
    interpreter = venv / ("Scripts/python.exe" if windows else "bin/python")
    launcher = venv / ("Scripts/pip.exe" if windows else "bin/pip")

    def run(command, *, fails_with=None):
        result = subprocess.run(command, cwd=tmp_path, capture_output=True, text=True, timeout=600)
        if fails_with:
            assert result.returncode != 0, result.stdout
            assert fails_with in result.stdout + result.stderr, result.stdout + result.stderr
        else:
            assert result.returncode == 0, result.stdout + result.stderr
        return result.stdout + result.stderr

    def install(source, *, old_entry=False, no_deps=False, fails_with=None):
        entry = previous if old_entry else ROOT
        command = (shell if old_entry else current_shell) + [
            str(entry / f"install{extension}"), *root_options,
        ]
        command += ["-Source", "local", "-RepoDir", str(source)] if windows else [
            "--source=local", f"--repo-dir={source}",
        ]
        if no_deps:
            command.append("-NoDeps" if windows else "--no-deps")
        output = run(command, fails_with=fails_with)
        assert not transaction.exists()
        return output

    def installed_from(source):
        lock = (source / "requirements.lock").read_bytes()
        expected = re.search(rb"(?m)^pillow==([\d.]+)", lock).group(1).decode()
        assert (skill / "requirements.lock").read_bytes() == lock
        assert hashlib.sha256(lock).hexdigest() in receipt.read_text(encoding="utf-8")
        run([sys.executable, str(ROOT / "scripts/verify_managed_install.py"),
             "--repository", str(source), "--skill-dir", str(skill)])
        run([str(interpreter), "-c",
             f"from PIL import Image; assert Image.__version__ == {expected!r}; import claude_ads_core"])
        run([str(launcher), "--version"])
        if expected == "13.0.0":
            # Exercise the benign WOFF2 decoder route in the official wheel,
            # including the static FreeType/Brotli build on Windows.
            run([str(interpreter), "-c", """
from io import BytesIO
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from PIL import ImageFont
builder = FontBuilder(1000, isTTF=True)
builder.setupGlyphOrder([".notdef", "A"])
builder.setupCharacterMap({65: "A"})
pen = TTGlyphPen(None)
pen.moveTo((0, 0))
pen.lineTo((500, 0))
pen.lineTo((250, 750))
pen.closePath()
builder.setupGlyf({".notdef": TTGlyphPen(None).glyph(), "A": pen.glyph()})
builder.setupHorizontalMetrics({name: (500, 0) for name in [".notdef", "A"]})
builder.setupHorizontalHeader(ascent=800, descent=-200)
builder.setupNameTable({"familyName": "Smoke", "styleName": "Regular"})
builder.setupOS2()
builder.setupPost()
builder.font.flavor = "woff2"
font = BytesIO()
builder.save(font)
font.seek(0)
assert ImageFont.truetype(font, size=20).getlength("A") == 10
"""])

    def uninstall():
        run([*current_shell, str(ROOT / f"uninstall{extension}"), *root_options])
        for path in (venv, receipt, manifest, transaction, skill / "requirements.lock"):
            assert not path.exists()

    install(previous, old_entry=True)
    installed_from(previous)
    user_file = skill / "user-data.txt"
    user_file.write_text("keep", encoding="utf-8")
    old_receipt = receipt.read_bytes()
    for _ in range(2):
        install(ROOT, no_deps=True)
        installed_from(previous)
        assert receipt.read_bytes() == old_receipt
    uninstall()
    assert user_file.read_text(encoding="utf-8") == "keep"

    install(previous, old_entry=True)
    unrelated_cleanup = roots[0] / ".claude-ads-install-cleanup.user-owned"
    unrelated_cleanup.mkdir()
    unrelated_file = unrelated_cleanup / "keep.txt"
    unrelated_file.write_text("keep", encoding="utf-8")
    probe_dir = venv / "protected-cleanup"
    probe_file = probe_dir / "keep.txt"
    retired = None

    def restore_access():
        # Restore permissions even if an assertion fails before we learn
        # whether the probe stayed active or was atomically retired.
        retired_roots = roots[0].glob(".claude-ads-install-cleanup.*/committed")
        for directory in (probe_dir, transaction / "venv" / probe_dir.name,
                          *(root / "venv" / probe_dir.name for root in retired_roots)):
            if not directory.is_dir():
                continue
            if windows:
                file = directory / probe_file.name
                if file.exists():
                    run(["icacls", str(file), "/remove:d", sid])
                run(["icacls", str(directory), "/remove:d", sid])
            else:
                directory.chmod(0o755)

    for current, candidate in ((previous, ROOT), (ROOT, previous)):
        tracked = [manifest, receipt, skill / "requirements.lock", skill / "requirements.txt",
                   skill / "scripts/write_install_receipt.py", venv / "install-report.json"]
        before = {path: path.read_bytes() for path in tracked}
        sentinel = venv / "keep-until-success"
        sentinel.write_text("old runtime", encoding="utf-8")
        failed = tmp_path / f"failed-{candidate.name}"
        for directory in ("ads", "agents", "skills", "scripts", "claude_ads_core", "control-plane"):
            shutil.copytree(candidate / directory, failed / directory,
                            ignore=shutil.ignore_patterns("__pycache__"))
        for filename in ("requirements.txt", "requirements.lock"):
            shutil.copy2(candidate / filename, failed)
        writer = failed / "scripts/write_install_receipt.py"
        failure = "print('controlled receipt failure after pip check', flush=True)\n"
        if not windows and candidate == previous:
            failure += "import os, signal\nos.kill(os.getppid(), signal.SIGTERM)\n"
        writer.write_text(failure + "raise SystemExit(37)\n", encoding="utf-8")
        install(failed, fails_with="controlled receipt failure after pip check")
        assert {path: path.read_bytes() for path in tracked} == before
        assert sentinel.read_text(encoding="utf-8") == "old runtime"
        assert user_file.read_text(encoding="utf-8") == "keep"
        installed_from(current)
        if current == previous:
            probe_dir.mkdir()
            probe_file.write_text("old runtime", encoding="utf-8")
            if windows:
                identity = subprocess.check_output(["whoami", "/user", "/fo", "csv", "/nh"], text=True)
                sid = "*" + next(csv.reader(identity.splitlines()))[1]
                request.addfinalizer(restore_access)
                # Either DELETE on the file or DELETE_CHILD on its parent
                # could permit deletion on Windows. Deny both on the probe.
                run(["icacls", str(probe_dir), "/deny", f"{sid}:(DC)"])
                run(["icacls", str(probe_file), "/deny", f"{sid}:(DE)"])
            else:
                request.addfinalizer(restore_access)
                probe_dir.chmod(0o555)
                (venv / "cleanup-link").symlink_to(unrelated_cleanup, target_is_directory=True)
            with pytest.raises(PermissionError):
                probe_file.unlink()
            output = install(candidate)
            retired, = (path for path in roots[0].glob(".claude-ads-install-cleanup.*")
                        if path != unrelated_cleanup)
            assert "Deferred installation backup cleanup:" in output
            assert "".join(str(retired).split()) in "".join(output.split())
            state = retired / "committed"
            journal = state / ("undo.jsonl" if windows else "undo")
            assert journal.is_file() and ".venv" in journal.read_text(encoding="utf-8-sig")
            assert (state / "venv" / probe_dir.name / probe_file.name).read_text(
                encoding="utf-8") == "old runtime"
            installed_from(candidate)
            install(candidate, no_deps=True)
        else:
            install(candidate)
        assert not sentinel.exists()
        installed_from(candidate)

    install(ROOT)
    installed_from(ROOT)
    run([str(interpreter), "-c", r"""
from pathlib import Path
import sysconfig
probe = Path(sysconfig.get_path("purelib")) / "unexpected_probe-1.0.dist-info"
probe.mkdir()
(probe / "METADATA").write_text("Metadata-Version: 2.1\nName: unexpected-probe\nVersion: 1.0\n")
"""])
    install(ROOT)
    installed_from(ROOT)
    run([str(interpreter), "-c", """
from importlib import metadata
assert "unexpected-probe" not in {d.metadata["Name"] for d in metadata.distributions()}
"""])
    uninstall()
    assert user_file.read_text(encoding="utf-8") == "keep"
    assert unrelated_file.read_text(encoding="utf-8") == "keep"
    assert (retired / "committed/venv" / probe_dir.name / probe_file.name).is_file()
    restore_access()
    shutil.rmtree(retired)
    assert not retired.exists()
    assert unrelated_file.read_text(encoding="utf-8") == "keep"
