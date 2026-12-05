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
    "zh-Hant": "這些頁面託管於騰訊雲。網頁伺服器可能記錄訪客的 IP 位址、請求時間與路徑，用於維運網站、排除問題與保護服務。",
    "ja": "このページは Tencent Cloud で配信しています。ウェブサーバーは、サイトの運営、障害調査、サービスの保護のため、訪問者の IP アドレス、リクエスト日時、要求されたパスを記録する場合があります。",
    "ko": "이 페이지는 Tencent Cloud에서 호스팅합니다. 웹 서버는 사이트 운영, 장애 진단, 서비스 보호를 위해 방문자의 IP 주소, 요청 시간과 요청 경로를 기록할 수 있습니다.",
    "es": "Estas páginas se alojan en Tencent Cloud. El servidor web puede registrar la dirección IP del visitante, la hora de la solicitud y la ruta solicitada para mantener el sitio, diagnosticar problemas y proteger el servicio.",
    "fr": "Ces pages sont hébergées sur Tencent Cloud. Le serveur web peut consigner l’adresse IP du visiteur, l’heure et le chemin de la requête pour exploiter le site, diagnostiquer les problèmes et protéger le service.",
    "de": "Diese Seiten werden auf Tencent Cloud gehostet. Der Webserver kann die IP-Adresse des Besuchers, den Zeitpunkt der Anfrage und den angeforderten Pfad protokollieren, um die Website zu betreiben, Probleme zu untersuchen und den Dienst zu schützen.",
    "pt-BR": "Estas páginas são hospedadas na Tencent Cloud. O servidor web pode registrar o endereço IP do visitante, o horário da solicitação e o caminho solicitado para operar o site, diagnosticar problemas e proteger o serviço.",
}


def render(name, html, language_script, styles):
    html = html.replace('<link rel="stylesheet" href="site.css">', f"<style>\n{styles}\n</style>")
    html = html.replace('<script defer src="document-language.js"></script>', '')
    html = html.replace("</body>", f"<script>\n{language_script}\n</script>\n</body>")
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
        html = html.replace('href="./"', f'href="{PUBLIC_SITE}"')
    return html


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_directory", type=Path)
    output = parser.parse_args().output_directory.resolve()
    root = Path(__file__).resolve().parents[1]
    if output == root:
        parser.error("Choose a separate output directory to keep the GitHub Pages hosting notices.")
    output.mkdir(parents=True, exist_ok=True)
    styles = (root / "site.css").read_text(encoding="utf-8")
    language_script = (root / "document-language.js").read_text(encoding="utf-8")
    for name in ("privacy.html", "support.html"):
        html = (root / name).read_text(encoding="utf-8")
        (output / name).write_text(render(name, html, language_script, styles), encoding="utf-8")


if __name__ == "__main__":
    main()
