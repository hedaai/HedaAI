"""Check Git snapshots locally. Do not print suspicious content."""
from pathlib import Path
import re
import subprocess
import sys

VERSION = re.compile(rb"v(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*)){2}")
ALLOWED = re.compile(
    r"(?:AGENTS|CLAUDE|README(?:\.(?:de|es|fr|it|ja|ko|nl|pt|zh-CN|zh-TW))?)\.md"
    r"|llms\.txt|\.gitignore|\.githooks/(?:pre-commit|commit-msg|pre-push|check\.py)"
    r"|docs/(?:api|agents|mcp|zh-CN)\.md|docs/openapi\.json|examples/(?:mcp|shoot)\.json"
    r"|blog/README\.md|blog/(?:en|de|es|fr|it|nl|pt|zh)/(?:README|"
    r"product-photography-with-a-phone|product-photography-lighting-setup-at-home|"
    r"product-image-order-sequence)\.md"
)
RISK = re.compile(
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----|(?:hda_live_|whsec_|gh[pousr]_|github_pat_|sk-)[\w-]{8,}"
    r"|Bearer\s+[a-z0-9._+/=-]{8,}|AKIA[A-Z0-9]{16}"
    r"|(?:password|api[_-]?key|secret|token)[\"']?\s*[:=]\s*[\"']?[a-z0-9_./+-]{8,}"
    r"|(?:loca[l]host|\.interna[l])\b|\b(?:127\.|10\.|192\.168\.|172\.(?:1[6-9]|2\d|3[01])\.)\d+\.\d+"
    r"|file[:]//|/(?:root|home|Users)/|https?://[^/\s]+@|[?&](?:token|signature|key|preview)="
    r"|\x3c!--|\x00", re.I
)


def git(*args):
    return subprocess.check_output(["git", *args])


def check_email(identity):
    if not re.fullmatch(rb"[^<>]*<support@hedaai\.com> \d+ [+-]\d{4}", identity):
        sys.exit("Both Git author and committer must use support@hedaai.com.")


def message(raw):
    version = raw.removesuffix(b"\n")
    if not VERSION.fullmatch(version):
        sys.exit("Use only the public release version, e.g. v1.0.0.")
    return version


def snapshot(commit=None):
    entries = git("ls-tree", "-rz", commit) if commit else git("ls-files", "-sz")
    for entry in entries.split(b"\0"):
        if not entry:
            continue
        meta, name = entry.split(b"\t", 1)
        path = name.decode()
        mode, second, third = meta.split()
        if not ALLOWED.fullmatch(path) or mode not in (b"100644", b"100755"):
            sys.exit("Unapproved path or file type. Review the snapshot privately.")
        blob = third if commit else second
        content = git("cat-file", "blob", blob).decode()
        if RISK.search(content):
            sys.exit(f"Review possible sensitive content in {path}.")


def outgoing():
    checked = set()
    for line in sys.stdin:
        _, head, ref, old = line.split()
        if not head.strip("0"):
            continue
        if ref.startswith("refs/tags/"):
            tag = ref.removeprefix("refs/tags/").encode()
            if git("cat-file", "-t", head) != b"commit\n" or tag != message(
                git("cat-file", "commit", head).split(b"\n\n", 1)[1]
            ):
                sys.exit("Use a lightweight tag matching the public commit version.")
        revision = f"{old}..{head}" if old.strip("0") else head
        for commit in git("rev-list", revision).splitlines():
            if commit not in checked:
                headers, body = git("cat-file", "commit", commit).split(b"\n\n", 1)
                for role in (b"author ", b"committer "):
                    identities = [line for line in headers.split(b"\n") if line.startswith(role)]
                    if len(identities) != 1:
                        sys.exit("Missing or ambiguous commit identity.")
                    check_email(identities[0][len(role):])
                message(body)
                snapshot(commit)
                checked.add(commit)


if __name__ == "__main__":
    if len(sys.argv) == 1:
        for role in ("GIT_AUTHOR_IDENT", "GIT_COMMITTER_IDENT"):
            check_email(git("var", role).rstrip(b"\n"))
        snapshot()
    elif sys.argv[1] == "message":
        message(Path(sys.argv[2]).read_bytes())
    elif sys.argv[1] == "push":
        outgoing()
    else:
        sys.exit("Unknown check.")
