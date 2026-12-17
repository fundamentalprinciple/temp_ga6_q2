# GA6 Autonomous Cloud Agent ("The Chart Without a CSV")

A beginner-friendly, cloud-hosted AI agent that runs on **GitHub Actions** to monitor GA6 Question 2 while you sleep—even when your laptop is completely switched off.

> **Privacy & Safety Note:**
> * **Never upload secrets or personal data:** Do **not** commit `storage_state.json`, `storage_state.b64.txt`, your GitHub Personal Access Token (`GH_PAT`), your AI Pipe token (`AIPIPE_TOKEN`), your DeepSeek API key (`DEEPSEEK_API_KEY`), or your personal `GA6_URL` (which contains your student email and `quizSign` token) to any repository. Store them **only** in **GitHub Repository Secrets**.
> * **Built-in leak & log protection:** `chart_watcher_agent.py` automatically registers the dynamic chart URL with GitHub Actions' `::add-mask::` filter before navigating (so your email and `quizSign` token are redacted as `***` even if an error occurs) and scans `report.json`, `README.md`, and `extract.txt` before pushing to abort if any sensitive pattern is detected.
> * **Private vs. Public Agent Repo (Actions Minutes):**
>   * Free **Private** repos get **2,000 Actions minutes/month** (~33 hours of continuous polling).
>   * **Public** repos get **unlimited free Actions minutes**. Your repo secrets stay encrypted and hidden even in a public repo, and `::add-mask::` hides the dynamic chart link in logs. If you use a Public agent repo for unlimited minutes, make sure you never commit any credential files, and switch it back to **Private** (or delete the logs) once you score `1/1`.
> * **Delete local cookie files immediately:** Once the Base64 session string is in GitHub Secrets, delete `storage_state.json` and `storage_state.b64.txt` from your machine.
> * **Revoke your token when done:** After you receive `Best score: 1`, delete the Personal Access Token from your GitHub Developer Settings.
> * **Use at your own risk:** This template is shared for educational purposes. You are responsible for verifying your own submission and following course guidelines.

---

## How It Works
1. **Agent repo (`fundamentalprinciple/temp_ga6_q2`):** Runs a headless Chromium browser in the cloud, checks GA6 every 25 seconds, and automatically chains a new 5-hour run if the chart window hasn't opened yet.
2. **Public report repo (`fundamentalprinciple/temp2`):** Receives only the sanitized `report.json`, `README.md`, and `extract.txt` in a single atomic commit.
3. **Auto-submit:** Grabs the exact commit permalink (`https://github.com/<user>/<repo>/blob/<sha>/report.json`), pastes it into GA6, clicks **Submit and grade**, and stops once `Best score: 1` is achieved.

---

## Prerequisites

1. **GitHub account.** Two repos already exist: `fundamentalprinciple/temp_ga6_q2` (agent) and `fundamentalprinciple/temp2` (public report).
2. **AI Pipe token** (`AIPIPE_TOKEN`, free, used first), **DeepSeek API key** (`DEEPSEEK_API_KEY`, fallback only), and **GitHub Personal Access Token** (`GH_PAT`).
3. **`uv`** installed on your laptop (optional; used once to export your GA6 login session).

---

## Setup

### Step 1: Check the Repositories
1. The report repo `fundamentalprinciple/temp2` must be **Public** so the grader can open the submitted permalink.
2. Use **Public** for the agent repo `fundamentalprinciple/temp_ga6_q2` if you want unlimited free GitHub Actions minutes (recommended for multi-day waiting; secrets stay encrypted and hidden). Choose **Private** if you only plan to run it during night hours (free accounts get 2,000 private minutes/month).

### Step 2: Generate a GitHub Personal Access Token
1. Go to GitHub **Settings** → **Developer settings** → **Personal access tokens** → **Tokens (classic)** → **Generate new token (classic)**.
2. Set **Note** to `ga6-agent`, **Expiration** to `7 days` (or `30 days`), and check **`repo`** and **`workflow`**.
3. Click **Generate token** and copy the `ghp_...` token temporarily.

### Step 3: Export Your GA6 Login Session (One-Time)
Cloud servers are blocked by Google's 2FA/CAPTCHA, so you log in once on your laptop and export your cookies.

1. Download `capture_ga6_login_script.py` from this repo into a temporary folder.
2. Open `capture_ga6_login_script.py`, replace `PASTE_YOUR_GA6_URL_HERE` with your actual GA6 page URL, and save.
3. Run in PowerShell / Terminal:
   ```bash
   uv run --with playwright playwright install chromium
   uv run capture_ga6_login_script.py
   ```
4. Sign into GA6 in the Chrome window that opens until **Question 2 ("The chart without a CSV")** is visible.
5. Return to your terminal and press **Enter**. This creates `storage_state.b64.txt`.

### Step 4: Add the 6 Secrets to Your Agent Repo
In `fundamentalprinciple/temp_ga6_q2`, go to **Settings → Secrets and variables → Actions → New repository secret** and add:

| Secret Name | Value |
|---|---|
| `GA6_STORAGE_STATE` | Entire Base64 text from `storage_state.b64.txt` |
| `GA6_URL` | Your full GA6 assignment page URL |
| `AIPIPE_TOKEN` | Your AI Pipe token (free, used first) |
| `DEEPSEEK_API_KEY` | Your DeepSeek API key (`sk-...`, fallback only) |
| `GH_PAT` | Your `ghp_...` token with `repo` and `workflow` scopes |
| `PUBLIC_REPO` | `fundamentalprinciple/temp2` (no `https://github.com/`) |

> **Security reminder:** Delete `storage_state.json` and `storage_state.b64.txt` from your machine immediately after saving the secrets.
>
> **LLM order:** The agent calls AI Pipe first (`gpt-4o-mini` by default). It uses DeepSeek only if `AIPIPE_TOKEN` is missing or an AI Pipe request fails. The run log prints which provider worked.

### Step 5: Start & Verify Before Sleeping
1. Open the **Actions** tab in `fundamentalprinciple/temp_ga6_q2` → click **GA6 Chart Scheduler** in the left sidebar.
2. Click **Run workflow** → green **Run workflow** button.
3. Wait ~10 seconds, refresh, click the running job → **watch** → expand **Run chart watcher**.
4. Confirm you see:
   ```text
   [HH:MM:SS] Closed. Sleeping 25s...
   ```
   Once you see this printing every 25 seconds, your login session is working and you can shut down your laptop.

---

## Troubleshooting

* **"Run workflow" button is missing:** Your `ga6_scheduler.yml` has a YAML indentation error. Re-copy the exact `.github/workflows/ga6_scheduler.yml` from this repo.
* **Logs say `ERROR: Session expired`:** Re-run `capture_ga6_login_script.py` on your laptop and update the `GA6_STORAGE_STATE` secret.
* **Running out of GitHub Actions minutes (Private repo):** Cancel the running workflow, verify no secret files were ever committed, switch your agent repo to **Public** (Settings → Danger Zone → Change visibility) for unlimited free minutes, and restart the workflow.
