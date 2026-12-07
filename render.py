import json
import sys
from html import escape
from pathlib import Path
from string import Template
from urllib.request import Request, urlopen

site = Path(sys.argv[1])
release = json.loads((site / "release.json").read_text(encoding="utf-8"))
template = Template(Path("index.template.html").read_text(encoding="utf-8"))
version = release["versionName"]
sha = release["sha256"]
primary = "download/yougui-danji.apk"
ecs_url = (
    "https://yougui-app-download.pages.dev/downloads/app-releases/danji/"
    f"{sha}/yougui-danji-{version}.apk"
)
try:
    with urlopen(Request(ecs_url, method="HEAD", headers={"User-Agent": "DDYouguiReleaseCheck/1.0"}), timeout=8) as response:
        if (response.geturl() == ecs_url
                and response.headers.get("X-Yougui-Data-Source") == "beijing-ecs-apk"
                and response.headers.get("ETag") == f'"{sha}"'
                and response.headers.get("Content-Length") == str(release["sizeBytes"])):
            primary = ecs_url
except (OSError, ValueError):
    pass

page = template.substitute(
    primary=escape(primary, quote=True),
    app_name=escape(release.get('appName', '游归')),
    version=escape(release["versionName"]),
    size=f'{release["sizeBytes"] / 1_000_000:.1f}',
    sha=escape(release["sha256"]),
    fallback=escape(release["downloadUrl"], quote=True),
)
(site / "index.html").write_text(page, encoding="utf-8")