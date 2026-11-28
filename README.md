# Live Digital Payment Fraud Detection

A beginner-friendly Streamlit + Machine Learning academic demonstration. It includes a synthetic CSV dataset, a Random Forest model, a dashboard, a transaction-analysis form, history, dataset explorer, and model metrics.

> **Important:** `data/transactions.csv` is synthetic sample data created for learning. This app is not connected to a real bank, UPI service, or payment gateway. Its predictions can be wrong and must not be used to approve or block real payments.

## 1. Project files

```text
Live_Digital_Payment_Fraud_Detection/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .streamlit/
│   └── config.toml
└── data/
    └── transactions.csv
```

Keep `app.py`, `requirements.txt`, and the `data` folder at the repository's top level. Do not upload only `app.py`; the CSV is required.

## 2. Install the tools (Windows)

1. Install Python 3.12 (64-bit) from https://www.python.org/downloads/ . During installation, select **Add Python to PATH**.
2. Install VS Code from https://code.visualstudio.com/ .
3. Install Git from https://git-scm.com/downloads .
4. Restart VS Code after installing these tools.

## 3. Open the project in VS Code

1. Extract the ZIP file using **Extract All**.
2. Open VS Code → **File** → **Open Folder**.
3. Select the extracted `Live_Digital_Payment_Fraud_Detection` folder (the folder that directly contains `app.py`).
4. Open **Terminal → New Terminal**.
5. Check the folder contents:

   ```powershell
   dir
   ```

   You should see `app.py`, `requirements.txt`, `README.md`, and the `data` folder.

## 4. Create a clean Python environment

In the VS Code terminal, run each command separately:

```powershell
py -3.12 --version
```

If it says Python 3.12, continue:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If PowerShell refuses to activate the environment, use the VS Code terminal dropdown to open **Command Prompt**, then run:

```cmd
.venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Test the libraries:

```powershell
python -c "import streamlit, pandas, numpy, sklearn, plotly; print('ALL LIBRARIES WORKING')"
```

## 5. Run the website locally

```powershell
python -m streamlit run app.py
```

Open the local address shown in the terminal, normally http://localhost:8501 . To stop the server, click the terminal and press `Ctrl+C`.

### If Windows says an application-control policy blocked a file

This is a Windows security/managed-application policy issue, not a normal Python code error. Do not turn off Windows security or run unknown scripts to bypass it. Check **Windows Security → Protection history** for the exact blocked item. If Windows says an organization or application-control policy blocked it, contact the device administrator or Microsoft support for an approved resolution. You can still try the cloud deployment steps below; local execution is not required to upload the source to GitHub.

## 6. Upload the project to GitHub

1. Sign in at https://github.com/ .
2. Click **New repository**.
3. Repository name: `live-digital-payment-fraud-detection`.
4. Choose **Public** (or Private if you prefer).
5. Leave **Add a README**, `.gitignore`, and license unselected because this ZIP already contains those files.
6. Click **Create repository**.
7. In VS Code, make sure the terminal is in the project folder (the folder containing `app.py`). Run:

   ```powershell
   git --version
   git init
   git add .
   git status
   git commit -m "Initial payment fraud detection project"
   git branch -M main
   ```

8. Copy the HTTPS repository address from GitHub. Then run this command, replacing the URL with your own repository URL:

   ```powershell
   git remote add origin https://github.com/YOUR-USERNAME/live-digital-payment-fraud-detection.git
   git push -u origin main
   ```

9. Refresh the GitHub repository page. Check that `app.py`, `requirements.txt`, and `data/transactions.csv` are visible.

If `git remote add` says `remote origin already exists`, run `git remote -v` and use the existing correct remote; do not add it again.

## 7. Deploy on Streamlit Community Cloud

1. Open https://share.streamlit.io/ .
2. Choose **Continue with GitHub** and authorize Streamlit.
3. Choose **Create app** / **Deploy an app**.
4. Select your repository `YOUR-USERNAME/live-digital-payment-fraud-detection`.
5. Branch: `main`.
6. Main file path: `app.py`.
7. In advanced settings, select Python 3.12 if the option is shown.
8. Click **Deploy** and wait for the build to finish.
9. Streamlit will provide a public `*.streamlit.app` URL.

The app needs the CSV committed to GitHub in `data/transactions.csv`; otherwise it cannot load the dataset. Streamlit Cloud installs packages from `requirements.txt`.

## 8. Update the deployed website later

After editing files in VS Code, run:

```powershell
git add .
git commit -m "Update project"
git push
```

Streamlit Community Cloud normally redeploys after a new commit reaches the connected GitHub branch.

## 9. Vercel note

This project is a Python Streamlit app. Streamlit Community Cloud is the straightforward hosting option. Vercel does not natively host a standard Streamlit server as a normal Vercel project; using Vercel would require rebuilding the app with a Vercel-compatible frontend/backend architecture.
