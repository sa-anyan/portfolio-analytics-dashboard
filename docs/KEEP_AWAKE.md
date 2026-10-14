# Scheduled deployed-app check

The `Keep Streamlit dashboard awake` GitHub Actions workflow opens the deployed
app in headless Chromium every eight hours: 00:17, 08:17 and 16:17 UTC.
It clicks Streamlit's wake-up button if needed and requires both the app heading
and portfolio-builder heading to render. A plain HTTP 200 is not treated as proof
that Streamlit is running. It then holds the browser session for 20 seconds.

This runs on GitHub independently of Codex and your computer. It makes no AI API
calls, uses no Codex credits, and does not load demo portfolios or upload data.
Its browser dependencies are separate from the dashboard requirements.

## Enable and check

Merge the workflow and script into the repository's default branch. Open the
repository's Actions tab, select **Keep Streamlit dashboard awake**, and choose
**Run workflow** to test it immediately. Later visits run automatically. Failures
are visible in Actions and follow your GitHub workflow notification preferences.

## Limits

- Streamlit Community Cloud sleeps after 12 hours without traffic; an eight-hour
  interval leaves some room for scheduling delays. This is best effort, not an
  uptime guarantee.
- GitHub can delay or drop scheduled runs during heavy load. Public-repository
  scheduled workflows are disabled after 60 days without repository activity.
  Re-enable the workflow in Actions if necessary.
- Standard GitHub-hosted runners are free for public repositories. Private
  repositories use the account's Actions allowance and may incur charges.
- If the app later requires login or its headings change, update the script.
- Visiting the app does not preserve another user's session or uploaded files.

## Run elsewhere

Use Python 3.12 or later and run:

```sh
python3 -m venv .venv-keep-awake
.venv-keep-awake/bin/python -m pip install -r scripts/requirements-keep-awake.txt
.venv-keep-awake/bin/python -m playwright install chromium
.venv-keep-awake/bin/python scripts/keep_awake.py
```

Any scheduler on a machine that stays on can execute the last command every eight
hours. On Linux, Chromium may also need `playwright install --with-deps chromium`.

References:
- https://docs.streamlit.io/deploy/streamlit-community-cloud/manage-your-app
- https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule
- https://docs.github.com/en/billing/concepts/product-billing/github-actions
