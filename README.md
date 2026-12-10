# Tibebu Mulat — Data Science Portfolio

Dark-mode Streamlit portfolio for **Tibebu Mulat**, 4th-year Data Science student at Bahir Dar University.

Includes Home / About, filterable GitHub projects, an interactive agro-ecological zone simulator, skills analytics, and a contact form.

## Run locally

```powershell
cd C:\Users\hp\Desktop\heimen
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

On macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Open the URL Streamlit prints (usually `http://localhost:8501`).

---

## Push this project to GitHub

You need [Git](https://git-scm.com/downloads) and a [GitHub](https://github.com) account (`tibebu2112`).

### A. Create an empty repository on GitHub

1. Open [https://github.com/new](https://github.com/new).
2. **Repository name:** `data-science-portfolio` (or any name you like).
3. Leave it **Public** (required for free Streamlit Community Cloud).
4. Do **not** add a README, .gitignore, or license (this folder already has them).
5. Click **Create repository**.

### B. From PowerShell in this folder

```powershell
cd C:\Users\hp\Desktop\heimen

git init
git add app.py requirements.txt README.md .gitignore .streamlit/config.toml assets/profile.jpg
git commit -m "Add Streamlit data science portfolio"
git branch -M main
git remote add origin https://github.com/tibebu2112/data-science-portfolio.git
git push -u origin main
```

Replace `data-science-portfolio` if you used a different repo name.

**Sign-in:** GitHub no longer accepts account passwords for `git push`. Use one of:

- **GitHub CLI:** `gh auth login`, then push again
- **Personal Access Token:** GitHub → Settings → Developer settings → Personal access tokens. When Git asks for a password, paste the token
- **GitHub Desktop** (clone / publish this folder)

If the folder is already a git repo:

```powershell
git add app.py requirements.txt README.md .gitignore .streamlit/config.toml assets/profile.jpg
git commit -m "Update Streamlit data science portfolio"
git push -u origin main
```

If `git remote add origin` fails because a remote already exists:

```powershell
git remote set-url origin https://github.com/tibebu2112/data-science-portfolio.git
git push -u origin main
```

---

## Deploy on Streamlit Community Cloud

1. Confirm the repo is **public** and contains `app.py` and `requirements.txt` at the **root**.
2. Go to [https://share.streamlit.io](https://share.streamlit.io) (or [https://share.streamlit.io/deploy](https://share.streamlit.io/deploy)).
3. Sign in with **GitHub** and authorize Streamlit.
4. Click **Create app** / **New app**.
5. Fill in:
   - **Repository:** `tibebu2112/data-science-portfolio`
   - **Branch:** `main`
   - **Main file path:** `app.py`
6. Click **Deploy**. Cloud installs packages from `requirements.txt` and uses `.streamlit/config.toml` for the dark theme.
7. When the app is live, copy the `https://….streamlit.app` URL onto LinkedIn and your CV.

### After you edit the site

```powershell
git add -A
git commit -m "Update portfolio"
git push
```

Streamlit Cloud rebuilds from `main` automatically.

### If the Cloud build fails

- Open **Manage app** → logs.
- Confirm `requirements.txt` lists `streamlit`, `pandas`, `numpy`, `plotly`, `scikit-learn`.
- Confirm the main file path is exactly `app.py` (not `src/app.py`).

---

## Optional personalization

In `app.py` at the top:

- Set `EMAIL = "you@example.com"` to show mailto links.
- Set `LINKEDIN` to your real profile URL.
- Replace the **Download CV** text file with a PDF: put `Tibebu_Mulat_CV.pdf` in this folder and point `st.download_button` at that file.

## Pages

| Nav | What you get |
| --- | --- |
| Home & About | Hero, KPI cards, ARARI / CodeAlpha / BDU timeline |
| Featured Projects | Filterable cards (Agriculture, Healthcare, Automation) |
| ML Playground | Live AEZ + crop advisor with Plotly radar and bar charts |
| Skills & Analytics | Plotly bars and radar by skill group |
| Contact & Hire Me | Links + Streamlit form with confirmation |
