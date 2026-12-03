# LoanLedger

A lending API that will grow into a loan risk scoring service.

## Run the backend

    cd backend
    source .venv/Scripts/activate
    python -m fastapi dev app/main.py

Open http://127.0.0.1:8000/docs

## Run the frontend

    cd frontend
    python -m http.server 5500

Open http://127.0.0.1:5500

## Data

The dataset is not stored in this repository. Download the SuperLender
files from the Zindi challenge and place the CSV files in `backend/data/`.