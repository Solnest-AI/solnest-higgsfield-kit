#!/usr/bin/env python3
"""
Regenerate the full Higgsfield model catalog from the LIVE API.

Why this exists: the official `higgsfield-generate` skill ships a hand-written
references/model-catalog.md that documents ~51 of the live display names and
omits entire families (3D, upscalers/restoration, background removal, audio,
speech-to-text). That file also lives under ~/.agents/skills/, which the
`npx skills add higgsfield-ai/skills` installer REPLACES wholesale, so editing
it in place is destroyed on the next update (verified 2026-09-20).

This script writes into an UNMANAGED skill directory instead, and derives every
fact from `higgsfield model list/get`, so it cannot go stale or be clobbered.

Usage:
    <python> build_catalog.py [--out PATH] [--no-params]

Exit codes:
    0  catalog written
    1  could not reach the Higgsfield API / not authenticated
    2  wrote a catalog but some models failed metadata lookup (partial)
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime
import json
import pathlib
import shutil
import subprocess
import sys

CLI = shutil.which("higgsfield") or "higgsfield"

# Write next to this script's own skill folder, wherever it is installed.
DEFAULT_OUT = (
    pathlib.Path(__file__).resolve().parent.parent / "references" / "model-catalog-full.md"
)

# Ordering + headings for the type groups the API reports.
TYPE_ORDER = ["image", "video", "3d", "audio", "data", "text"]
TYPE_HEADING = {
    "image": "Image models",
    "video": "Video models",
    "3d": "3D models",
    "audio": "Audio models",
    "data": "Data / analysis models",
    "text": "Text models",
}

# Families the official catalog does not document. Used only to flag rows so a
# reading agent knows these are reachable but absent from the upstream doc.
UNDOCUMENTED_HINT_TYPES = {"3d", "audio", "data"}


def run_cli(args: list[str], timeout: int = 60) -> str:
    """Run the higgsfield CLI and return stdout, raising on failure."""
    proc = subprocess.run(
        [CLI, *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
    )
    if proc.returncode != 0:
        raise RuntimeError(
            f"`higgsfield {' '.join(args)}` failed (rc={proc.returncode}): "
            f"{(proc.stderr or proc.stdout).strip()[:300]}"
        )
    return proc.stdout


def fetch_models() -> list[dict]:
    raw = run_cli(["model", "list", "--json"])
    data = json.loads(raw)
    if isinstance(data, dict):
        data = data.get("models") or data.get("data") or []
    if not isinstance(data, list) or not data:
        raise RuntimeError("model list returned no models")
    return data


def fetch_params(job_type: str) -> tuple[str, list[dict] | None]:
    """Return (job_type, params) or (job_type, None) if lookup failed."""
    try:
        raw = run_cli(["model", "get", job_type, "--json"], timeout=45)
        detail = json.loads(raw)
        params = detail.get("params")
        return job_type, params if isinstance(params, list) else None
    except Exception:
        return job_type, None


def fmt_params(params: list[dict] | None) -> tuple[str, str]:
    """Return (required_str, notable_optional_str) for a table row."""
    if params is None:
        return "_lookup failed_", "_lookup failed_"
    required = [p.get("name", "?") for p in params if p.get("required")]
    optional = [p.get("name", "?") for p in params if not p.get("required")]
    # Keep the table readable; full schema is one `model get` away.
    req = "`" + "`, `".join(required) + "`" if required else "none"
    if optional:
        shown = optional[:6]
        opt = "`" + "`, `".join(shown) + "`"
        if len(optional) > len(shown):
            opt += f" +{len(optional) - len(shown)} more"
    else:
        opt = "none"
    return req, opt


def build(models: list[dict], params_by_type: dict[str, list[dict] | None]) -> str:
    now = datetime.datetime.now().astimezone().strftime("%Y-%m-%d %H:%M %Z")
    by_type: dict[str, list[dict]] = {}
    for m in models:
        by_type.setdefault(m.get("type", "other"), []).append(m)

    counts = ", ".join(
        f"{len(by_type[t])} {t}" for t in TYPE_ORDER if t in by_type
    )

    out: list[str] = []
    out.append("# Higgsfield Model Catalog (COMPLETE, generated)")
    out.append("")
    out.append(
        f"**{len(models)} models** reachable right now ({counts}). "
        f"Generated {now} from the live API by `scripts/build_catalog.py`."
    )
    out.append("")
    out.append(
        "This is the COMPLETE inventory. The official `higgsfield-generate` skill's "
        "`references/model-catalog.md` documents only the mainstream image and video "
        "lineup and omits every 3D, audio, data, and restoration/utility model below. "
        "When a brief needs 3D, upscaling, background removal, deflicker, outpaint, "
        "text-to-speech, or transcription, use THIS file. For prose guidance on the "
        "mainstream image/video models, the upstream catalog is still the better read."
    )
    out.append("")
    out.append("## How to use an entry")
    out.append("")
    out.append("```bash")
    out.append("higgsfield model get <job_type> --json          # full param schema")
    out.append('higgsfield generate cost <job_type> --prompt "..."   # credits BEFORE you fire')
    out.append('higgsfield generate create <job_type> --prompt "..."  # returns a bare job UUID')
    out.append("higgsfield generate wait <job-id>              # blocks, prints the output URL")
    out.append("```")
    out.append("")
    out.append(
        "`generate create` prints ONLY a job UUID with no URL. That is normal, not a "
        "failure. `generate wait` is what returns the CloudFront asset URL. Nothing "
        "runs locally: every model executes on Higgsfield's servers, so all of this "
        "needs network and credits."
    )
    out.append("")
    out.append("---")
    out.append("")

    seen_types = [t for t in TYPE_ORDER if t in by_type]
    seen_types += [t for t in sorted(by_type) if t not in TYPE_ORDER]

    for t in seen_types:
        rows = sorted(by_type[t], key=lambda m: m.get("display_name", ""))
        heading = TYPE_HEADING.get(t, f"{t} models")
        out.append(f"## {heading} ({len(rows)})")
        out.append("")
        if t in UNDOCUMENTED_HINT_TYPES:
            out.append(
                f"> Not covered by the upstream `model-catalog.md`. These are fully "
                f"reachable via the CLI; the upstream doc simply does not mention them."
            )
            out.append("")
        out.append("| Model | `job_type` | Required params | Key optional params |")
        out.append("|---|---|---|---|")
        for m in rows:
            jt = m.get("job_type", "?")
            req, opt = fmt_params(params_by_type.get(jt))
            name = m.get("display_name", jt)
            out.append(f"| {name} | `{jt}` | {req} | {opt} |")
        out.append("")

    out.append("---")
    out.append("")
    out.append("## Regenerating")
    out.append("")
    out.append("```bash")
    out.append(
        '"$HOME/solnest/higgsfield-kit/bin/py" "$HOME/.claude/skills/solnest-higgsfield-catalog/scripts/build_catalog.py"'
    )
    out.append("```")
    out.append("")
    out.append(
        "Re-run after any Higgsfield release. This file is generated: edit the script, "
        "not the output. It lives OUTSIDE `~/.agents/skills/` on purpose, because "
        "`npx skills add higgsfield-ai/skills` replaces everything under there."
    )
    out.append("")
    return "\n".join(out)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=pathlib.Path, default=DEFAULT_OUT)
    ap.add_argument(
        "--no-params",
        action="store_true",
        help="skip per-model schema lookups (much faster, thinner tables)",
    )
    args = ap.parse_args()

    if not shutil.which(CLI) and not pathlib.Path(CLI).exists():
        print(f"higgsfield CLI not found at {CLI}", file=sys.stderr)
        return 1

    try:
        models = fetch_models()
    except Exception as exc:
        print(f"could not list models: {exc}", file=sys.stderr)
        return 1

    params_by_type: dict[str, list[dict] | None] = {}
    failed: list[str] = []

    if not args.no_params:
        job_types = [m.get("job_type") for m in models if m.get("job_type")]
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
            for jt, params in pool.map(fetch_params, job_types):
                params_by_type[jt] = params
                if params is None:
                    failed.append(jt)

    text = build(models, params_by_type)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(text, encoding="utf-8")

    print(f"wrote {args.out} ({len(models)} models, {len(text)} bytes)")
    if failed:
        print(
            f"WARNING: {len(failed)} model(s) had no param schema: "
            f"{', '.join(sorted(failed)[:10])}",
            file=sys.stderr,
        )
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
