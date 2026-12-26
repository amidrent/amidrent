#!/usr/bin/env python3
"""Verify GitHub profile README hygiene, relative asset links, and SVG validity.

Checks performed:
  1. XML well-formedness & dimensions (1200x420) for every SVG under assets/.
  2. Relative links and srcset/src/href targets in README.md resolve inside repo.
  3. Zero forbidden substrings (stale Landlock ABI 8 claims, private local paths,
     private repo URLs, internal hostnames/IPs, secrets/tokens).
  4. Optional --render-check: renders dark & light SVGs to 1200x420 PNGs using
     rsvg-convert or headless Chromium/chrome-headless-shell and validates PNG
     headers + dimensions.
"""

from __future__ import annotations

import argparse
import glob
import os
import pathlib
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
EXPECTED_SVGS = (
    "assets/architecture-map-dark.svg",
    "assets/architecture-map-light.svg",
)
EXPECTED_WIDTH = 1200
EXPECTED_HEIGHT = 420

# Forbidden patterns checked case-insensitively across README.md and assets/*.svg
FORBIDDEN_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("stale Landlock claim", re.compile(r"landlock\s+abi", re.IGNORECASE)),
    ("stale Landlock mention", re.compile(r"\blandlock\b", re.IGNORECASE)),
    ("private home path", re.compile(r"/home/[a-z0-9._-]+", re.IGNORECASE)),
    ("macOS Users path", re.compile(r"/Users/[a-z0-9._-]+", re.IGNORECASE)),
    (
        "private repo link",
        re.compile(
            r"github\.com/amidrent/(personal-intel|optimization|moml-course|rlvr-opt-verifiers|kronfluence-rlvr-tda|armwrestling-world-model)(?![A-Za-z0-9._-])",
            re.IGNORECASE,
        ),
    ),
    (
        "internal hostnames",
        re.compile(r"\b(cloud-hub|cloud-worker|mydum-cloud-bb-hub|getbb\.app)\b", re.IGNORECASE),
    ),
    (
        "private IPv4 / loopback address",
        re.compile(r"\b(?:10\.\d{1,3}\.\d{1,3}\.\d{1,3}|192\.168\.\d{1,3}\.\d{1,3}|172\.(?:1[6-9]|2\d|3[0-1])\.\d{1,3}\.\d{1,3}|127\.0\.0\.1:\d+)\b"),
    ),
    (
        "secret token prefix",
        re.compile(r"\b(sk-[A-Za-z0-9]{16,}|ghp_[A-Za-z0-9]{20,}|gho_[A-Za-z0-9]{20,}|AIza[0-9A-Za-z\-_]{25,}|xox[baprs]-[A-Za-z0-9-]{10,})\b"),
    ),
    (
        "credential file path",
        re.compile(r"(auth\.json|antigravity-oauth-token|\.env\b|id_rsa|id_ed25519)", re.IGNORECASE),
    ),
)


def parse_svg_size(raw: str | None) -> int | None:
    if not raw:
        return None
    m = re.fullmatch(r"\s*(\d+(?:\.\d+)?)(?:px)?\s*", raw)
    return int(round(float(m.group(1)))) if m else None


def check_svgs(errors: list[str]) -> list[pathlib.Path]:
    assets_dir = REPO_ROOT / "assets"
    if not assets_dir.is_dir():
        errors.append("Missing assets/ directory.")
        return []

    svg_files = sorted(assets_dir.glob("*.svg"))
    for rel in EXPECTED_SVGS:
        p = REPO_ROOT / rel
        if not p.is_file():
            errors.append(f"Missing required SVG: {rel}")

    for svg_path in svg_files:
        rel = svg_path.relative_to(REPO_ROOT)
        try:
            tree = ET.parse(svg_path)
            root = tree.getroot()
        except ET.ParseError as exc:
            errors.append(f"Invalid XML in {rel}: {exc}")
            continue

        tag = root.tag.split("}")[-1]
        if tag != "svg":
            errors.append(f"Root tag of {rel} is <{tag}>, expected <svg>.")

        w = parse_svg_size(root.attrib.get("width"))
        h = parse_svg_size(root.attrib.get("height"))
        vb = root.attrib.get("viewBox", "")
        if w != EXPECTED_WIDTH or h != EXPECTED_HEIGHT:
            errors.append(
                f"{rel}: expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}, got {w}x{h}."
            )
        if vb.strip() != f"0 0 {EXPECTED_WIDTH} {EXPECTED_HEIGHT}":
            errors.append(
                f"{rel}: expected viewBox '0 0 {EXPECTED_WIDTH} {EXPECTED_HEIGHT}', got {vb!r}."
            )

        # Ensure no external <image href="http..."> or <script> tags exist in SVGs
        for elem in root.iter():
            local = elem.tag.split("}")[-1].lower()
            if local == "script":
                errors.append(f"{rel}: disallowed <script> element in SVG.")
            for attr, val in elem.attrib.items():
                if attr.endswith("href") and re.match(r"^\s*https?://", val, re.IGNORECASE):
                    errors.append(f"{rel}: external href {val!r} disallowed in SVG.")

    return svg_files


def check_readme_links(readme_text: str, errors: list[str]) -> None:
    # Markdown links [text](target) and HTML src/srcset/href attributes
    md_targets = re.findall(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", readme_text)
    html_targets = re.findall(
        r"""(?:src|srcset|href)\s*=\s*["']([^"']+)["']""", readme_text, re.IGNORECASE
    )

    for raw_target in md_targets + html_targets:
        target = raw_target.strip().split()[0]
        if not target or target.startswith("#"):
            continue
        if re.match(r"^(https?://|mailto:)", target, re.IGNORECASE):
            continue
        # Strip anchor/query on relative paths
        rel_part = target.split("#", 1)[0].split("?", 1)[0]
        if not rel_part:
            continue
        resolved = (REPO_ROOT / rel_part).resolve()
        try:
            resolved.relative_to(REPO_ROOT.resolve())
        except ValueError:
            errors.append(f"Relative path escapes repo root: {target}")
            continue
        if not resolved.exists():
            errors.append(f"Broken relative link in README.md: {target}")

    # Verify both dark and light SVG banners are referenced in README.md
    for rel in EXPECTED_SVGS:
        if rel not in readme_text:
            errors.append(f"README.md does not reference {rel}")

    if "prefers-color-scheme: dark" not in readme_text or "prefers-color-scheme: light" not in readme_text:
        errors.append("README.md must use <picture> with prefers-color-scheme dark & light sources.")


def check_hygiene(files: list[pathlib.Path], errors: list[str]) -> None:
    for path in files:
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(REPO_ROOT)
        for label, pattern in FORBIDDEN_PATTERNS:
            for match in pattern.finditer(text):
                line_no = text.count("\n", 0, match.start()) + 1
                errors.append(
                    f"Hygiene violation ({label}) in {rel}:{line_no}: matched {match.group(0)!r}"
                )


def find_renderer() -> tuple[str, str] | None:
    rsvg = shutil.which("rsvg-convert")
    if rsvg:
        return ("rsvg-convert", rsvg)

    # Check standard Chrome / Playwright binaries
    candidates: list[str] = []
    for name in ("chromium", "chromium-browser", "google-chrome", "google-chrome-stable"):
        found = shutil.which(name)
        if found:
            candidates.append(found)

    home = pathlib.Path.home()
    candidates.extend(
        sorted(
            glob.glob(str(home / ".cache/ms-playwright/chromium-*/chrome-linux*/chrome")),
            reverse=True,
        )
    )
    candidates.extend(
        sorted(
            glob.glob(
                str(
                    home
                    / ".cache/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-linux*/chrome-headless-shell"
                )
            ),
            reverse=True,
        )
    )

    for cand in candidates:
        if os.path.isfile(cand) and os.access(cand, os.X_OK):
            return ("chromium", cand)
    return None


def read_png_dimensions(png_path: pathlib.Path) -> tuple[int, int]:
    data = png_path.read_bytes()
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{png_path} is not a valid PNG file")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def render_svg_to_png(
    renderer: tuple[str, str],
    svg_path: pathlib.Path,
    png_path: pathlib.Path,
    bg_hex: str,
) -> None:
    kind, binary = renderer
    if kind == "rsvg-convert":
        subprocess.run(
            [
                binary,
                "--width",
                str(EXPECTED_WIDTH),
                "--height",
                str(EXPECTED_HEIGHT),
                "--background-color",
                bg_hex,
                "--output",
                str(png_path),
                str(svg_path),
            ],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        return

    # Wrap SVG inside a zero-margin HTML page with the target GitHub canvas background
    html_path = png_path.with_suffix(".html")
    svg_markup = svg_path.read_text(encoding="utf-8")
    html_path.write_text(
        f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<style>
  html, body {{
    margin: 0;
    padding: 0;
    width: {EXPECTED_WIDTH}px;
    height: {EXPECTED_HEIGHT}px;
    background: {bg_hex};
    overflow: hidden;
  }}
  svg {{
    display: block;
    width: {EXPECTED_WIDTH}px;
    height: {EXPECTED_HEIGHT}px;
  }}
</style>
</head>
<body>{svg_markup}</body>
</html>
""",
        encoding="utf-8",
    )

    cmd = [
        binary,
        "--headless",
        "--disable-gpu",
        "--no-sandbox",
        "--hide-scrollbars",
        "--force-device-scale-factor=1",
        f"--window-size={EXPECTED_WIDTH},{EXPECTED_HEIGHT}",
        f"--screenshot={png_path}",
        html_path.as_uri(),
    ]
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if res.returncode != 0 or not png_path.is_file():
        raise RuntimeError(
            f"Chromium render failed (exit {res.returncode}): {res.stderr.strip()[:400]}"
        )


def check_render(svg_files: list[pathlib.Path], out_dir: pathlib.Path | None, errors: list[str]) -> None:
    renderer = find_renderer()
    if renderer is None:
        errors.append("No SVG renderer found (need rsvg-convert or headless Chromium).")
        return

    tmp_ctx = None
    if out_dir is None:
        tmp_ctx = tempfile.TemporaryDirectory(prefix="amidrent-svg-check-")
        target_dir = pathlib.Path(tmp_ctx.name)
    else:
        out_dir.mkdir(parents=True, exist_ok=True)
        target_dir = out_dir

    try:
        for svg_path in svg_files:
            bg = "#0d1117" if "dark" in svg_path.stem.lower() else "#ffffff"
            png_path = target_dir / f"{svg_path.stem}.png"
            try:
                render_svg_to_png(renderer, svg_path, png_path, bg)
                w, h = read_png_dimensions(png_path)
                size = png_path.stat().st_size
                if (w, h) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
                    errors.append(
                        f"Rendered {png_path.name}: expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}, got {w}x{h}."
                    )
                if size < 5000:
                    errors.append(
                        f"Rendered {png_path.name} is suspiciously small ({size} bytes)."
                    )
                else:
                    print(
                        f"[render] OK {svg_path.name} -> {png_path} ({w}x{h}, {size} bytes, via {renderer[0]})"
                    )
            except Exception as exc:
                errors.append(f"Failed rendering {svg_path.name}: {exc}")
    finally:
        if tmp_ctx is not None:
            tmp_ctx.cleanup()


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify GitHub profile README and SVG assets.")
    parser.add_argument(
        "--render-check",
        action="store_true",
        help="Render all assets/*.svg to 1200x420 PNGs and validate output.",
    )
    parser.add_argument(
        "--render-out",
        type=pathlib.Path,
        default=None,
        help="Optional directory to keep rendered PNGs for visual inspection.",
    )
    args = parser.parse_args()

    errors: list[str] = []
    readme_path = REPO_ROOT / "README.md"
    if not readme_path.is_file():
        print("FAIL: README.md not found.", file=sys.stderr)
        return 1

    svg_files = check_svgs(errors)
    readme_text = readme_path.read_text(encoding="utf-8")
    check_readme_links(readme_text, errors)
    check_hygiene([readme_path, *svg_files], errors)

    if args.render_check or args.render_out is not None:
        check_render(svg_files, args.render_out, errors)

    if errors:
        print("PROFILE VERIFICATION FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(
        f"PROFILE VERIFICATION PASSED: README.md + {len(svg_files)} SVG(s) valid, links intact, 0 hygiene violations."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
