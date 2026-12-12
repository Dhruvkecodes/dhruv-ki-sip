# Quest API

## Run locally

Install the dependencies and start the API:

```powershell
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

You can also start the API directly from the backend file:

```powershell
python "import requests.py"
```

Open `http://127.0.0.1:8000/docs` to try the endpoints in FastAPI's interactive API page.

## Endpoints

- `POST /quests` with `{"hearts": 1}`, `{"hearts": 2}`, or `{"hearts": 3}` creates a quest and returns its ID.
- `GET /quests/{quest_id}` returns the created quest, or `404` if the ID is unknown.
- Hearts outside the integer range 1–3 are rejected with `422`.
