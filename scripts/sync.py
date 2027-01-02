"""Mirror the published AlterLab agent skills from alterlab.io.

Only files served publicly by https://alterlab.io/.well-known/agent-skills/index.json
are fetched. Each SKILL.md is verified against its digest in the index.
"""
import hashlib
import json
import pathlib
import re
import sys
import urllib.request

BASE = "https://alterlab.io"
ROOT = pathlib.Path(__file__).resolve().parent.parent


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "alterlab-skills-mirror"})
    return urllib.request.urlopen(req, timeout=30).read()


def main():
    index = json.loads(get(f"{BASE}/.well-known/agent-skills/index.json"))
    skills = index["skills"]
    if len(skills) < 5:
        sys.exit("index lists fewer than 5 skills; refusing to mirror")
    for s in skills:
        name = s["name"]
        body = get(s["url"])
        if "sha256:" + hashlib.sha256(body).hexdigest() != s["digest"]:
            sys.exit(f"digest mismatch for {name}")
        # The generated, digest-verified skill declares the helper's actual
        # filename. Skill slugs use hyphens; Python helper filenames may use
        # underscores. A missing declared helper must fail the mirror job.
        helpers = sorted(set(re.findall(rb"`scripts/([A-Za-z0-9_-]+\.py)`", body)))
        helper_files = {}
        for helper in helpers:
            script = helper.decode("ascii")
            helper_files[script] = get(f"{BASE}/agent-skills/{name}/scripts/{script}")
        d = ROOT / "agent-skills" / name
        d.mkdir(parents=True, exist_ok=True)
        (d / "SKILL.md").write_bytes(body)
        for script, data in helper_files.items():
            (d / "scripts").mkdir(parents=True, exist_ok=True)
            (d / "scripts" / script).write_bytes(data)


if __name__ == "__main__":
    main()
