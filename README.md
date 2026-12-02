# AI Healthcare Assistant

A beginner-friendly Django chatbot that uses the Groq API to provide general health and wellness information. It is not a diagnostic or treatment tool.

## Setup (Windows PowerShell)

Run these commands from the folder containing `manage.py`:

```powershell
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env` and replace `GROQ_API_KEY` with your own key from https://console.groq.com/keys. Never share this key or commit `.env` to GitHub.

Then run:

```powershell
python manage.py makemigrations chatbot
python manage.py migrate
python manage.py check
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

If PowerShell blocks activation, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

If `requirements.txt` is not found, first `cd` into the project folder that contains `manage.py` and `requirements.txt`.

## Safety
The assistant provides general educational information only. It does not diagnose diseases or prescribe medicines. For urgent symptoms, seek immediate medical attention.
