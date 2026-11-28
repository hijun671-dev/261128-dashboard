# Dashboard refresh (hanil-dashboard, https://hanil-dashboard-8ot.pages.dev/)
Run at the end of each worklog cycle (07/12/18/23 KST).
1. Get repo: git clone https://github.com/hijun671-dev/261128-dashboard (PAT: vault "GitHub PAT work-journal (hijun671-dev)", tools vault write-file, copy to workspace; delete after use).
2. Update src/tasks.json from the user's open todos (tools todos list/query --owner user). Each item: id, title, note, link, linkLabel. Write neutral, outcome-level titles. No accounts, tokens, emails, private reasons. Drop closed todos.
3. Update src/auto.json if an automation was added/stopped (status 가동 or 진행).
4. export CLOUDFLARE_API_TOKEN=$(cat <vault file>); bash scripts/deploy.sh. It pulls project data from the public worklog JSON, runs a privacy filter, deploys, checks data.json.
5. git commit src public; push. Delete the token files. Verify the live page returns 200.
Projects need no manual step; they follow the worklog site data.
