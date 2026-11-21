# Deployment workflows

[deploy-netlify.yml](deploy-netlify.yml) packages and checks public assets, then deploys to Netlify through GitHub-hosted Ubuntu jobs. The deployment job requires the check job to succeed. It runs only by explicit workflow dispatch on main.
