# Website packaging

[package-site.py](package-site.py) creates and checks the public website package under ignored `tmp/public-site/`. The allowlist contains two HTML entry points, the logo, the landscape image and response headers. Internal reference screenshots and company documents stay in the repository.

The [Netlify deployment workflow](../.github/workflows/deploy-netlify.yml) runs the check job and then deploys its artifact on GitHub-hosted Ubuntu. Dispatch explicitly from main after deployment is authorised. Configure repository secrets `NETLIFY_AUTH_TOKEN` and `NETLIFY_SITE_ID` for the target Netlify Free project.
