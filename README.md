# Lab 1: Working with a Public REST API Using Python

Fetches the last 7 days of NASA's Astronomy Picture of the Day (APOD) from its
public REST API, stores each entry in an `ApodEntry` class, and prints a
formatted summary.

## Setup (Windows)

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Put your API key in `.env` (get a free one at https://api.nasa.gov;
`DEMO_KEY` works for testing):

```
NASA_API_KEY=your_key_here
```

## Run

```
python apod_summary.py
```

## Files

- `apod_summary.py`: the program
- `requirements.txt`: dependencies (requests, python-dotenv)
- `.env`: your API key (private, never upload it)
- `.gitignore`: keeps `.env` and `venv/` out of Git
