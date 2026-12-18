# ☁ Cloud File Storage

A small self-hosted file store with a web dashboard, built with Python and Flask. Upload, browse, search, download and delete files kept in one central storage folder.

![Cloud File Storage dashboard](docs/dashboard.png)

## Features

- **Upload** files by drag-and-drop or with the file picker (up to 25 MB each)
- **Dashboard** listing every file with its size and last-modified time, plus total files and storage used
- **Instant search** that filters the file list as you type
- **Download** any file with one click
- **Delete** with a confirmation step
- **Central storage** in a local `uploads/` folder

## Security

File uploads are a common way into a web app, so the app guards against the usual mistakes:

- Uploaded file names are cleaned with Werkzeug's `secure_filename()`, so a name like `../app.py` can't write outside `uploads/`
- Downloads go through `send_from_directory()`, which refuses paths outside `uploads/`
- Deleting is a `POST` request that refuses names pointing outside `uploads/`, so a plain link or a crawler can't delete files
- Uploads over 25 MB are rejected with a clear message
- Flask's debug mode is off unless you turn it on yourself

## Tech stack

- **Backend:** Python, Flask
- **Frontend:** HTML, CSS, JavaScript
- **Storage:** local file system

## How it works

```
Browser  ──►  Flask app (app.py)  ──►  uploads/ folder
   ▲                │
   └── dashboard ◄──┘  (templates/index.html)
```

| Route | Method | What it does |
|---|---|---|
| `/` | GET | Dashboard with the file list |
| `/upload` | POST | Saves the uploaded file to `uploads/` |
| `/download/<filename>` | GET | Sends the file as a download |
| `/delete/<filename>` | POST | Deletes the file |

## How to run

You need Python 3.9 or later.

1. Clone the repository:

   ```bash
   git clone https://github.com/shamit64/CloudFileStorage.git
   cd CloudFileStorage
   ```

2. Create a virtual environment and install the dependencies:

   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS / Linux
   source venv/bin/activate

   pip install -r requirements.txt
   ```

3. Start the app:

   ```bash
   python app.py
   ```

4. Open <http://127.0.0.1:5000> in your browser.

To develop with auto-reload and the Flask debugger, start it with `FLASK_DEBUG=1` (only on your own machine, never on a server others can reach).

## Project structure

```
CloudFileStorage/
├── app.py               # Flask routes: dashboard, upload, download, delete
├── requirements.txt
├── templates/
│   └── index.html       # dashboard page
├── static/
│   ├── style.css
│   └── script.js        # search and drag-and-drop upload
├── docs/
│   └── dashboard.png
└── uploads/             # created on first run; not committed
```

## Future enhancements

- File versioning, so uploading a file with the same name doesn't replace the old one
- User accounts, so each person sees only their own files
- Folders and sharing links
- Cloud storage backend (for example Amazon S3)

## License

MIT, see [LICENSE](LICENSE).
