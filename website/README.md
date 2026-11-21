# Company website source

The public English website uses the internal [design specification](../company/DESIGN.md). Product requirements and acceptance gaps are tracked in the [website project](../projects/company-website/README.md).

| File | Purpose |
| --- | --- |
| [build.py](build.py) | Shared HTML templates, page content, static generation, route checks and public asset allowlist |
| [content.py](content.py) | Service content and owner-approved public project records |
| [styles.css](styles.css) | Responsive shared brand layout, typography, controls and field states |
| [site.js](site.js) | Mobile menu and browser-only brief generation and download |

Run `python3 scripts/package-site.py` from the repository root. Output is the ignored `tmp/public-site/` directory. It includes the company website and 404 page. Internal Design System HTML, Markdown and reference images are excluded.

Public project records are currently empty. The site provides project preparation guides. Contact details and public case study permissions remain to be supplied. The brief tool creates a local text file and sends no enquiry. Do not describe it as an enquiry delivery service.

The commercial interior is generated brand imagery with no claimed project identity. Asset provenance is recorded in [brand-assets](../company/brand-assets/README.md).
