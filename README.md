# Scholarship 2026 — Registration Form

A single self-contained HTML page (interactive form overlaid on the provided
artwork) wrapped in a tiny Streamlit app so it can be deployed on
Streamlit Community Cloud.

## Files
- `app.py` — Streamlit entry point, embeds `scholarship-2026.html`
- `scholarship-2026.html` — the actual form (images are embedded inline, no external assets needed)
- `requirements.txt` — Python dependencies

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Note on submissions
The form tries to use the browser's `window.storage` API to remember
submissions. That API only exists inside Claude.ai's artifact viewer — in a
normal browser (including Streamlit) it isn't available, so the form falls
back to an in-memory list automatically. That list resets on page refresh.
If you want submissions to persist on the deployed site, they need to be sent
to a real backend (a database, Google Sheet, Airtable, Formspree, etc.).
