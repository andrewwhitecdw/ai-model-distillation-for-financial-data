from pathlib import Path
import re

WORKFLOW = Path(__file__).resolve().parents[2] / ".github" / "workflows" / "blueprint-qa.yml"


def test_imagepull_tolerance_summary_matches_wait():
    """The logged ImagePull tolerance summary must match the actual _CI_IMGPULL_MAX."""
    text = WORKFLOW.read_text(encoding="utf-8")

    max_match = re.search(r"local _CI_IMGPULL_MAX=(\d+)", text)
    assert max_match, "_CI_IMGPULL_MAX not found in workflow"
    max_checks = int(max_match.group(1))

    msg_match = re.search(
        r'patches_applied\.append\("ImagePull tolerance \((\d+) checks / (\d+) min\)"\)',
        text,
    )
    assert msg_match, "ImagePull tolerance summary message not found"
    msg_checks = int(msg_match.group(1))
    msg_minutes = int(msg_match.group(2))

    assert msg_checks == max_checks, (
        f"summary says {msg_checks} checks but _CI_IMGPULL_MAX={max_checks}"
    )
    assert msg_minutes == max_checks * 10 // 60, (
        f"summary says {msg_minutes} min for {max_checks} checks @ 10s/check"
