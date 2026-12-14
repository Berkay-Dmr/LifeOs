import re
from pathlib import Path


def test_build_exe_job_can_create_github_releases():
    project_root = Path(__file__).resolve().parents[2]
    workflow = (project_root / ".github" / "workflows" / "ci.yml").read_text(
        encoding="utf-8"
    )
    job_start = re.search(r"(?m)^  build-exe:\s*$", workflow)
    assert job_start is not None

    next_job = re.search(r"(?m)^  [\w-]+:\s*$", workflow[job_start.end() :])
    job_end = (
        job_start.end() + next_job.start()
        if next_job is not None
        else len(workflow)
    )
    build_job = workflow[job_start.end() : job_end]

    assert re.search(
        r"(?m)^    permissions:\s*\n      contents: write\s*$",
        build_job,
    )
