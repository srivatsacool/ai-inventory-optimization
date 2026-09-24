# Streamlit App Keep-Alive Worker Setup Guide

This guide explains how to keep your Streamlit Community Cloud application (`https://ai-inventory-optimization-buildsrivatsa.streamlit.app`) permanently active, awake, and responsive.

---

## 1. Why Streamlit Apps Go to Sleep

Streamlit Community Cloud automatically hibernates free applications after several days of inactivity. When asleep:
- Visitors see a hibernation screen: *"Zzz... This app has gone to sleep due to inactivity"*.
- Waking the app takes 30–90 seconds while the container re-spins.

To prevent hibernation and keep the dashboard warm and instant, we provide two complementary mechanisms:
1. **GitHub Actions Scheduled Worker** (Zero-cost, built into this repository).
2. **External Uptime Monitor** (Optional, 24/7 redundant pings every 5–15 minutes).

---

## 2. GitHub Actions Scheduled Worker (Included)

A fully automated workflow is located at [`.github/workflows/keep-alive.yml`](file:///D:/Brain/07_Research/AI-INVENTORY-OPTIMIZATION/.github/workflows/keep-alive.yml) with script [`scripts/keep_alive.py`](file:///D:/Brain/07_Research/AI-INVENTORY-OPTIMIZATION/scripts/keep_alive.py).

### How it Works:
- **Cron Schedule:** Runs automatically every 6 hours (`00:00`, `06:00`, `12:00`, `18:00 UTC`).
- **Health Probing:** Sends structured HTTP requests to:
  - Root: `https://ai-inventory-optimization-buildsrivatsa.streamlit.app/`
  - Health endpoint: `https://ai-inventory-optimization-buildsrivatsa.streamlit.app/_stcore/health`
- **Wake-up Trigger:** If a sleeping or waking screen is detected, it triggers warm-up requests.
- **Inactivity Guard:** Uses `gautamkrishnar/keepalive-workflow` to ensure GitHub does not disable the scheduled action after 60 days without repository commits.

### Manual One-Click Trigger:
1. Go to your GitHub repository in your browser.
2. Click the **Actions** tab.
3. In the left sidebar, click **Streamlit Keep-Alive Worker**.
4. Click **Run workflow** -> **Run workflow**.

---

## 3. Important: Streamlit Cloud App Visibility (Public vs Private)

When probed without authentication cookies, your app currently returns:
```http
HTTP/1.1 303 See Other
Location: https://share.streamlit.io/-/auth/app?redirect_uri=...
```

### Recommendation for Public Access:
If your research dashboard is meant to be viewed publicly on your website (`/lab`):
1. Log in to [share.streamlit.io](https://share.streamlit.io).
2. Find the app `ai-inventory-optimization-buildsrivatsa`.
3. Open **App Settings** (`⋮` menu -> **Settings**).
4. Under **General / Permissions**, ensure the app is set to **Public** (*"Anyone with the link can view"*).
5. Once public, visitors to your website can see and interact with the embedded lab without being redirected to a Streamlit login prompt.

### If You Prefer to Keep it Private:
If viewer authentication is required, the worker still touches the Streamlit Cloud routing gateway to verify that the domain and routing layer are active. You can also pass an authentication cookie:
1. Open your app in an authenticated browser tab and copy the `streamlit_session` cookie.
2. In your GitHub repository, go to **Settings** -> **Secrets and variables** -> **Actions**.
3. Create a repository secret named `STREAMLIT_COOKIE` with value `streamlit_session=<your-token>`.

---

## 4. Redundant 24/7 Monitor (UptimeRobot / Cron-job.org)

For continuous 5-minute health monitoring with email alerts if your app ever crashes or runs out of memory:

### Option A: UptimeRobot (Free 5-minute checks)
1. Sign up for free at [uptimerobot.com](https://uptimerobot.com).
2. Click **+ Add New Monitor**:
   - **Monitor Type:** `HTTP(s)`
   - **Friendly Name:** `AI Inventory Streamlit Lab`
   - **URL (or IP):** `https://ai-inventory-optimization-buildsrivatsa.streamlit.app/_stcore/health`
   - **Monitoring Interval:** `5 minutes` or `15 minutes`
3. Click **Create Monitor**.

### Option B: Cron-Job.org (Free 1-minute checks)
1. Sign up for free at [cron-job.org](https://cron-job.org).
2. Click **Create Cronjob**:
   - **Title:** `Streamlit Lab Keepalive`
   - **URL:** `https://ai-inventory-optimization-buildsrivatsa.streamlit.app/_stcore/health`
   - **Execution schedule:** Every 15 minutes.
3. Save the job.

---

## 5. Local Testing

You can run the keep-alive worker locally at any time:

```bash
# Standard ping
python scripts/keep_alive.py

# With verbose JSON output
python scripts/keep_alive.py --json

# Custom URL or timeout
python scripts/keep_alive.py --url https://ai-inventory-optimization-buildsrivatsa.streamlit.app --timeout 30
```
