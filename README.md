# Employee CRUD App – Run Instructions

Follow these steps to get the Flask application in this folder running locally.

## 1. Prerequisites
- **Python** 3.8 or newer (3.10+ recommended).
- **pip**, bundled with modern Python builds.
- Windows PowerShell or Command Prompt.

> Tip: Run `python --version` and `pip --version` to confirm the tooling you will be using.

## 2. Create & Activate a Virtual Environment
From the project root (`CrudApp`):

```powershell
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install --upgrade pip
```

Keep the shell open so the environment stays active during the rest of the session. If you open a new shell later, re-run `.\.venv\Scripts\activate`.

## 3. Install Dependencies
`app.py` only imports Flask and Flask_SQLAlchemy, so install them explicitly:

```powershell
pip install Flask Flask_SQLAlchemy
```

(If you later add packages, capture them with `pip freeze > requirements.txt`.)

## 4. Initialize the SQLite Database
The app points SQLAlchemy at `sqlite:///employee.db`, which resolves to `instance/employee.db`. The file is created automatically, but it is safer to create the schema before the first run:

```powershell
python
>>> from app import db
>>> db.create_all()
>>> exit()
```

You should now see `instance/employee.db` on disk.

## 5. Run the Development Server
Stay inside the activated virtual environment and start the Flask app directly (the script already enables debug mode):

```powershell
python app.py
```

Expected console output includes `* Running on http://127.0.0.1:5000`. Open that URL in a browser.

## 6. Verify the CRUD Flow
1. **Create** – On the home page (route `/`, template `templates/index.html`), add an employee via the form.
2. **Read** – Newly created entries appear immediately in the table below the form.
3. **Update** – Click “Update” next to a row to visit `/update/<id>` and edit the record (`templates/update.html`).
4. **Delete** – Click “Delete” to hit `/delete/<id>`; the row is removed after the redirect. (There is no confirmation dialog.)
5. **Static pages** – `/about` renders project info and `/list` shows a demo course list.

Close and restart the server to confirm data persists (since SQLite writes to disk).

## 7. Troubleshooting
- **Missing modules** – Re-run `pip install Flask Flask_SQLAlchemy` inside the virtual environment.
- **Database errors** – If you see integrity errors, ensure both `name` and `email` are filled; they are `nullable=False` in the model.
- **Stale database** – To wipe all data, delete `instance/employee.db` and redo step 4.
- **Port already in use** – Run `python app.py --port 5001` after modifying `app.run(debug=True, port=5001)` in `app.py` if needed.

With these steps complete, the app is fully operational in development mode.
