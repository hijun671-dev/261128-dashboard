#!/usr/bin/env bash
# needs CLOUDFLARE_API_TOKEN (vault: "Cloudflare deploy token (SNS autopost)", via tools vault write-file, copied to the workspace)
set -e; cd "$(dirname "$0")/.."
export CLOUDFLARE_ACCOUNT_ID=00f8f24b0380ddf9e50c47a4a124c1d2
python3 scripts/refresh.py
npx -y wrangler@3 pages deploy public --project-name hanil-dashboard --branch main --commit-dirty=true
curl -sf https://hanil-dashboard-8ot.pages.dev/data.json | head -c 120
