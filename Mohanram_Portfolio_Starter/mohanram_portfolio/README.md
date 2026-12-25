# Mohanram R — Portfolio Website

Responsive portfolio built with HTML, CSS, JavaScript, Python Flask and PostgreSQL (Neon-compatible).

## 1. Run locally in VS Code

1. Install Python 3.11 or newer.
2. Open this folder in VS Code.
3. Create and activate a virtual environment:

   Windows:
   ```powershell
   py -m venv .venv
   .venv\Scripts\activate
   ```

4. Install packages:
   ```powershell
   pip install -r requirements.txt
   ```

5. Start the website:
   ```powershell
   python app.py
   ```

6. Open `http://127.0.0.1:5000`.

By default, local testing uses SQLite. Set `DATABASE_URL` to your Neon PostgreSQL connection string to use Neon.

## 2. Add your resume PDF

Place your final PDF resume here:

`static/resume/Mohanram_R_Resume.pdf`

The Download Resume buttons download this file. It is not included because a final resume PDF was not supplied.

## 3. Configure Neon PostgreSQL

Create a Neon project and copy its PostgreSQL connection string. Set the Render environment variable:

- `DATABASE_URL` = your Neon connection string
- `SECRET_KEY` = a long random secret value

Never commit your Neon password or `.env` file to GitHub.

## 4. Deploy on Render

1. Push this project to a new GitHub repository.
2. In Render, create a **New Web Service** and connect that repository.
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn app:app`
5. Add `DATABASE_URL` and `SECRET_KEY` under Environment.
6. Deploy. Render will provide the public portfolio URL.

## Before publishing

- Confirm all personal details and project descriptions.
- Add the final resume PDF.
- Add GitHub repository URLs for projects if you want separate source-code links.
- Add a live demo URL for the Heart Disease Prediction project if one exists.
- Verify that each live project opens and is publicly accessible.
- Test the portfolio on desktop, tablet and real mobile devices.

## Important

The two supplied Render demo URLs are included as external project links. This starter package does not certify that those third-party apps are currently online; test each link before sharing your portfolio.
