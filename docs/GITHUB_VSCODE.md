# Connect VS Code to GitHub using Git commands

## One-time setup
1. Install Git and VS Code.
2. Sign in to GitHub in VS Code: click the Accounts/profile icon → **Sign in with GitHub**.
3. Open this project folder in VS Code.
4. Open **Terminal → New Terminal**.

Set your Git identity (usually once per computer):

```bash
git config --global user.name "Your Name"
git config --global user.email "your-github-verified-email@example.com"
```

## Create a GitHub repository and push
1. On GitHub, create a new repository named `hospital-appointment-imputation`.
2. Do not initialize it with a README, license, or `.gitignore` because this project already contains files.
3. In the VS Code terminal, run:

```bash
git init
git add .
git commit -m "Day 10: hospital appointment missing value imputation"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/hospital-appointment-imputation.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. VS Code/Git may open a browser sign-in flow. Complete it to authorize the push.

## Everyday workflow

```bash
git status
git add .
git commit -m "Describe your change"
git push
```

To download remote changes:

```bash
git pull
```

To check the configured GitHub remote:

```bash
git remote -v
```

If `origin` already exists, update it instead of adding it again:

```bash
git remote set-url origin https://github.com/YOUR-USERNAME/hospital-appointment-imputation.git
```

## Confirm CI
After pushing, open the repository on GitHub → **Actions**. The Tests workflow runs on every push and pull request. A green check means the configured test job passed.
