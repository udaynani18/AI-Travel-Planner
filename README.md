# AI Travel Planner

A local Streamlit frontend + FastAPI backend + Groq-hosted LLM application.

## Requirements
- Python 3.10+
- A Groq API key
- Internet connection for Groq inference

## Windows setup (PowerShell)

```powershell
cd path\to\ai_travel_planner_review
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and replace the placeholder with a newly generated Groq API key. Never commit `.env` to GitHub.

## Run the backend
Open Terminal 1 in the project folder:

```powershell
uvicorn main:app --reload
```

Check `http://127.0.0.1:8000/health` and API docs at `http://127.0.0.1:8000/docs`.

## Run the frontend
Open Terminal 2 in the same project folder, activate the same virtual environment, then:

```powershell
streamlit run app.py
```

Streamlit normally opens `http://localhost:8501`.

## Notes
- The project estimates costs using the LLM; it does not currently query live flight, train, hotel, restaurant, map, weather, or ticket inventory APIs.
- Verify all prices, schedules, opening hours, safety information, and availability before booking.
- If Groq retires or changes a model, update `GROQ_MODEL` in `.env` to a currently supported model available to your account.
