# 🎯 Number Guessing Game

A simple number guessing game built with **Python Flask** (backend) and vanilla **HTML / CSS / JavaScript** (frontend).

## How to Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Start the Flask server
python app.py
```

Then open **http://127.0.0.1:5000** in your browser.

## How to Play

- Guess a number between **1 and 100**
- You have **10 tries**
- The server tells you if your guess is too high or too low
- Win to build your streak!

## Project Structure

```
Number_Guess_Game/
├── app.py               # Flask backend (API routes)
├── requirements.txt     # Python dependencies
├── templates/
│   └── index.html       # Game UI template
└── static/
    ├── styles.css       # Styling
    └── script.js        # Frontend logic (fetch API calls)
```

## API Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| GET | `/` | Serve the game page |
| POST | `/api/new-game` | Start a new game |
| POST | `/api/guess` | Submit a guess |
| POST | `/api/reveal` | Give up and reveal the number |
