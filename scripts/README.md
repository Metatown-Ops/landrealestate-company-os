# Website packaging

[package-site.py](package-site.py) creates and checks the public website package under ignored `tmp/public-site/`. The allowlist contains the generated English company website, shared CSS and JavaScript, three brand assets, SEO files and response headers. Source pages and content are maintained in [website/](../website/README.md). Internal reference screenshots and company documents stay in the repository.

The [Netlify deployment workflow](../.github/workflows/deploy-netlify.yml) runs the check job and then deploys its artifact on GitHub-hosted Ubuntu. Dispatch explicitly from main after deployment is authorised. Configure repository secret `NETLIFY_AUTH_TOKEN`. An optional `NETLIFY_SITE_ID` selects an existing project. Otherwise the cloud workflow resolves or creates `landrealestate-design` in the owner-confirmed `hades217` Free Legacy team. The current seven-day token needs renewal after 28 November 2026 for future deployments.
