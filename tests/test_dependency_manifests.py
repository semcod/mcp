from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
MANIFESTS = (
    "llm-agent/requirements.txt",
    "mcp-docs/requirements.txt",
    "mcp-gateway/requirements.txt",
    "mcp-git-proxy/requirements.txt",
    "mcp-skills/requirements.txt",
    "mcp-webui/requirements.txt",
)


def test_dependency_manifests_are_present_and_pinned():
    for relative in MANIFESTS:
        path = ROOT / relative
        assert path.is_file(), relative
        lines = [
            line.strip()
            for line in path.read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.strip().startswith("#")
        ]
        assert lines, relative
        for line in lines:
            if line.startswith(("-", "git+", "http://", "https://")):
                continue
            assert re.match(r"^[A-Za-z0-9_.-]+(\[[^\]]+\])?(==|>=|<=|~=|!=)", line), f"{relative}: {line}"
