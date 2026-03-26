# PDF to Markdown Converter

A web application that converts PDF files to Markdown format.

## Run on Replit

1. Open this project in Replit
2. Click **Run** (or press `F5`)
3. The app will start on port 5000
4. Upload your PDF and get Markdown instantly!

## Run Locally

```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
python main.py
```

Then open http://localhost:5000

## Features

- Drag & drop PDF upload
- Extract text from all pages
- Convert tables to Markdown
- Copy to clipboard
- Download as .md file

## Project Structure

```
pdf-to-md/
├── main.py           # Entry point
├── pdf_to_md.py      # Conversion logic
├── templates/
│   └── index.html    # Frontend UI
├── requirements.txt  # Dependencies
├── replit.nix        # Replit environment
├── .replit           # Replit config
└── README.md
```

## Deploy

- **Replit**: Just open and click Run
- **Railway**: Connect GitHub repo, set `python main.py`
- **Render**: Connect repo, set build command `pip install -r requirements.txt`, run command `gunicorn main:app`
