# Notes
- Broke: "0-2 yrs" and "1-3 years" were judged on the wrong number, so freshers were missing.
- Broke: city and duplicate cleaning were case-sensitive.
- Fixed: experience uses the lowest number; city aliases and duplicate keys ignore case.
- Added: `search()` in `jobfeed/feed.py`, newest first, keeping the newest copy of a duplicate.
- Added: FastAPI `GET /jobs?city=Pune&q=analyst` in `server.py`, plus `requirements.txt`.
- Run: `pip install -r requirements.txt`, then `uvicorn server:app`.