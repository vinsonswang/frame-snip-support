"""Render the two Frame Snip documents for framesnip.ysgjw.com.

Usage: python3 _tools/render_domestic.py OUTPUT_DIRECTORY
The shared article text lives in privacy.html and support.html at the project root.
"""
import argparse
import re
from pathlib import Path

PUBLIC_SITE = "https://vinsonswang.github.io/frame-snip-support/"
FILING = '    <p class="icp-filing"><a href="https://beian.miit.gov.cn/">粤ICP备2026192151号-1</a></p>'
HOSTING = {
    "en": "These pages are hosted on Tencent Cloud. The web server may log a visitor’s IP address, request time and requested path. We use these logs to operate the website, diagnose problems and protect the service.",
    "zh": "这些页面托管在腾讯云。提供网页服务时，服务器可能记录访问 IP、请求时间和访问路径，用于维护网站、排查问题和保护服务安全。",
}


def render(name, html):
    if html.count("</footer>") != 1:
        raise ValueError(f"Expected one footer in {name}")
    html = html.replace("</footer>", f"{FILING}\n</footer>")
    if name == "privacy.html":
        for lang, text in HOSTING.items():
            paragraph = f'<p id="web-host-{lang}">'
            html, count = re.subn(f"{paragraph}.*?</p>", f"{paragraph}{text}</p>", html, flags=re.S)
            if count != 1:
                raise ValueError(f"Expected one {lang} website hosting notice")
    else:
        # The mainland site only serves the home, privacy and support pages.
        html = html.replace('href="guides/', f'href="{PUBLIC_SITE}guides/')
        html = html.replace('href="en/"', f'href="{PUBLIC_SITE}en/"')
        html = html.replace('href="./">视频取图产品介绍', f'href="{PUBLIC_SITE}">视频取图产品介绍')
    return html


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_directory", type=Path)
    output = parser.parse_args().output_directory.resolve()
    root = Path(__file__).resolve().parents[1]
    if output == root:
        parser.error("Choose a separate output directory to keep the GitHub Pages hosting notices.")
    output.mkdir(parents=True, exist_ok=True)
    for name in ("privacy.html", "support.html"):
        html = (root / name).read_text(encoding="utf-8")
        (output / name).write_text(render(name, html), encoding="utf-8")


if __name__ == "__main__":
    main()
