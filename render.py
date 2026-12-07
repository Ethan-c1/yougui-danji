import json
import sys
from html import escape
from pathlib import Path
from string import Template

site = Path(sys.argv[1])
release = json.loads((site / "release.json").read_text(encoding="utf-8"))
template = Template(Path("index.template.html").read_text(encoding="utf-8"))
page = template.substitute(
    app_name=escape(release.get('appName', '游归')),
    version=escape(release["versionName"]),
    size=f'{release["sizeBytes"] / 1_000_000:.1f}',
    sha=escape(release["sha256"]),
    fallback=escape(release["downloadUrl"], quote=True),
)
(site / "index.html").write_text(page, encoding="utf-8")