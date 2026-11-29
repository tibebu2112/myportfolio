# Tibebu Mulat — Data Science Portfolio

Dark-mode Streamlit portfolio for **Tibebu Mulat**, 4th-year Data Science student at Bahir Dar University. Includes featured GitHub projects, an interactive agro-ecological zone simulator, skills analytics, and a contact form.

Live stack: Python, Streamlit, Plotly, Pandas, NumPy.

## Run locally

```bash
cd heimen
python -m venv .venv
```

**Windows (PowerShell)**

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

**macOS / Linux**

```bash
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Open the URL Streamlit prints (usually `http://localhost:8501`).

## Push this project to GitHub

From the project folder, after [creating a GitHub account](https://github.com/signup) and installing [Git](https://git-scm.com/downloads):

1. Create a **new empty repository** on GitHub (no README, no .gitignore), for example `data-science-portfolio`.
2. In a terminal:

```bash
cd heimen
git init
git add app.py requirements.txt README.md .streamlit/config.toml
git commit -m "Add Streamlit data science portfolio"
git branch -M main
git remote add origin https://github.com/tibebu2112/data-science-portfolio.git
git push -u origin main
```

Replace `data-science-portfolio` with your actual repo name. If GitHub asks you to sign in, use a [personal access token](https://github.com/settings/tokens) as the password, or GitHub Desktop / GitHub CLI (`gh auth login`).

If the folder is already a git repo, skip `git init` and `git remote add origin` and only `add`, `commit`, and `push`.

## Deploy on Streamlit Community Cloud

1. Push the code to a **public** GitHub repository (private repos need a Streamlit Cloud paid plan).
2. Go to [https://share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
3. Click **Create app** / **New app**.
4. Select:
   - **Repository:** `tibebu2112/data-science-portfolio` (or your repo)
   - **Branch:** `main`
   - **Main file path:** `app.py`
5. Click **Deploy**. Streamlit installs `requirements.txt` and applies `.streamlit/config.toml`.
6. After the build finishes, share the `*.streamlit.app` URL on LinkedIn and your CV.

### After you change the app

```bash
git add -A
git commit -m "Update portfolio"
git push
```

Streamlit Cloud rebuilds from `main` automatically.

### Optional: custom email / LinkedIn

Edit the `EMAIL` and `LINKEDIN` constants at the top of `app.py`. The **Download CV** button currently serves a plain-text placeholder — swap it for a PDF by reading a `Tibebu_Mulat_CV.pdf` file in the same folder.

## Pages

| Nav | What you get |
| --- | --- |
| Home & About | Hero, KPI cards, ARARI / CodeAlpha / BDU timeline |
| Featured Projects | Filterable cards (Agriculture, Healthcare, Automation) |
| ML Playground | Live AEZ + crop advisor with Plotly radar and bar charts |
| Skills & Analytics | Plotly bars and radar by skill group |
| Contact & Hire Me | Links + Streamlit form with confirmation |
