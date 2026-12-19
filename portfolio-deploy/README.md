# Rama Satya Sai — Django Developer Portfolio

A responsive black-and-gold developer portfolio built with Django, HTML, CSS and JavaScript.

## Run locally

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/.

## Publish on GitHub

Create a public repository, for example `rama-satya-sai-portfolio`, then from this folder run:

```bash
git init
git add .
git commit -m "Add Django developer portfolio"
git branch -M main
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/rama-satya-sai-portfolio.git
git push -u origin main
```

Replace `YOUR_GITHUB_USERNAME` with your GitHub username. Never commit `.env`, passwords, API keys, or other secrets. The `.gitignore` file excludes common local-only files.

## Deploy on Render

This repository includes `render.yaml`. In Render, choose **New → Blueprint**, connect the GitHub repository, and apply the blueprint. Render reads the configuration and deploys the Django web service. The service uses `build.sh` to install packages, collect static files, and run migrations.

You can also create a **New → Web Service** manually with:

- Runtime: Python
- Build command: `bash build.sh`
- Start command: `gunicorn portfolio_site.wsgi:application`

Set these environment variables if configuring manually:

- `DJANGO_SECRET_KEY`: generate a secure secret in Render
- `DJANGO_DEBUG`: `False`
- `DJANGO_ALLOWED_HOSTS`: `.onrender.com`
- `DJANGO_CSRF_TRUSTED_ORIGINS`: `https://*.onrender.com`

## Notes

- The contact form sends email only after SMTP settings are configured. Without SMTP, it will show a friendly error and the direct email link remains available.
- The default SQLite database on a free web service is not persistent across all redeploys/restarts. This portfolio does not store portfolio content in the database; add a managed database if you later need persistent user-submitted data.
- Free web services may sleep after inactivity and take a short time to wake up on the next visit.
