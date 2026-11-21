"""Build the public design-system site from an explicit asset allowlist."""
from html.parser import HTMLParser
from pathlib import Path
import shutil
import re

root = Path(__file__).resolve().parents[1]
source = root / "company"
output = root / "tmp" / "public-site"
output.mkdir(parents=True, exist_ok=True)
# The output is task-owned, generated content only.
for child in output.iterdir():
    if child.is_dir():
        shutil.rmtree(child)
    else:
        child.unlink()

page = (source / "design-system.html").read_text()
# Reference screenshots and internal source notes remain in the private repository.
page = re.sub(r'<section class="section" id="reference">.*?</section>', "", page, flags=re.S)
page = page.replace('#reference', '#identity')
page = page.replace('href="DESIGN.md">DESIGN.md', 'href="#identity">Brand identity')
assets = ("landscape.webp", "landrealestate-logo-v1.png")
(output / "brand-assets").mkdir()
for name in assets:
    shutil.copy2(source / "brand-assets" / name, output / "brand-assets" / name)
(output / "index.html").write_text(page)
(output / "design-system.html").write_text(page)
(output / "_headers").write_text(
    "/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n"
)

class PageLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if "id" in attrs:
            if attrs["id"] in self.ids:
                raise ValueError("Duplicate element ID")
            self.ids.add(attrs["id"])
        for key in ("href", "src"):
            if key in attrs:
                self.links.append(attrs[key])

parser = PageLinks()
parser.feed(page)
for link in parser.links:
    if link.startswith(("https://", "mailto:", "tel:")):
        continue
    if link.startswith("#"):
        assert link[1:] in parser.ids, f"Missing anchor: {link}"
    else:
        assert (output / link).is_file(), f"Missing file: {link}"
expected = {"index.html", "design-system.html", "_headers"}
expected.update("brand-assets/" + name for name in assets)
actual = {str(path.relative_to(output)) for path in output.rglob("*") if path.is_file()}
assert actual == expected, "Unexpected public file"
print(f"Validated public package with {len(actual)} files.")
