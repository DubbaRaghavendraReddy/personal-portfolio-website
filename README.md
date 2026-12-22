# Personal Portfolio Website

A beginner-friendly portfolio website built with **Python (Flask), HTML, CSS and JavaScript**.

## Features
- Responsive layout with About, Skills, Projects and Contact sections.
- Mobile navigation menu using JavaScript.
- Contact form validation through a Python Flask endpoint.
- No database or third-party frontend framework required.

## Technologies Used
- Python
- Flask
- HTML5
- CSS3
- JavaScript

## Requirements
- Python 3.9 or newer
- pip

## Run on Windows (PowerShell)

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

## Run on macOS/Linux

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

## Customize Before Publishing
1. Replace `[Your Name]` and the About Me placeholder in `templates/index.html`.
2. Add your real contact details if you want them public.
3. Update skills and project descriptions to match your completed work.

## Note
The contact form validates submissions and displays a confirmation. It does not send emails or store messages. `debug=True` is for local development; turn it off before public deployment.