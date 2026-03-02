# AB-730 Mock Exam Quiz Application

A fully functional localhost web-based quiz application for the AB-730 Generative AI Fundamentals & Responsible AI exam with 30 questions.

## Features

✅ **All 30 Questions** - Complete AB-730 mock exam with:
- Section A: Generative AI fundamentals & Responsible AI (Q1–Q10)
- Section B: Prompting & conversation management (Q11–Q20)
- Section C: Drafting & analyzing business content (Q21–Q30)

✅ **Single & Multi-Select Support** - Automatically handles both question types

✅ **Real-time Progress Tracking** - Visual progress bar shows answers progress

✅ **Instant Feedback** - 
- Immediate score calculation
- Performance assessment (Excellent/Great/Good/Keep studying)
- Detailed answer review with correct answers shown

✅ **Responsive Design** - Works on desktop, tablet, and mobile

✅ **Easy to Use** - Clean, professional interface

## Quick Start

### Option 1: Using Python (Recommended)

1. **Open PowerShell/Command Prompt** in the quiz folder
2. **Run the server:**
   ```
   python server.py
   ```
3. **Your browser will open automatically** to `http://localhost:8000`
4. If not, manually open: `http://localhost:8000`
5. **Press Ctrl+C** to stop the server

### Option 2: Double-click run.bat (Windows)

1. Simply double-click `run.bat` in the quiz folder
2. The server will start automatically
3. Your browser will open to the quiz

### Option 3: Direct File Opening

- Simply double-click `index.html` in the quiz folder
- The quiz will open in your default browser

### Option 4: Using Another Web Server

If you don't have Python, use any built-in web server method:

**Windows - Using Node.js:**
```
npx http-server
```

**Windows - Using PHP (if installed):**
```
php -S localhost:8000
```

## How to Use the Quiz

1. **Read each question** carefully
2. **Select your answers:**
   - Single-answer questions: Pick ONE letter
   - Multi-select questions: Click ALL that apply (marked with "Choose TWO/THREE")
3. **Submit** when done or **Reset** to start over
4. **View Results:**
   - Your score and percentage
   - Performance feedback
   - Detailed answer review with correct answers

## File Structure

```
quiz/
├── index.html      ← Main quiz application (drag & drop to browser)
├── server.py       ← Python server script
├── run.bat         ← Windows batch file (double-click to start)
└── README.md       ← This file
```

## Answer Key Reference

**Section A:** 1B 2C 3AC 4B 5A 6B 7C 8BC 9C 10B
**Section B:** 11B 12AC 13B 14A 15ABD 16B 17B 18B 19BC 20B
**Section C:** 21B 22B 23AC 24B 25B 26A 27AC 28B 29B 30ABD

## Troubleshooting

**Port Already in Use?**
- Edit `server.py` and change `PORT = 8000` to `PORT = 8080` (or another number)

**Python not installed?**
- Download from python.org or use `index.html` directly

**Can't see answers after submit?**
- Scroll down - the results section may be below the fold

## Requirements

- A modern web browser (Chrome, Firefox, Edge, Safari)
- Python 3.x (optional, for running the server)

---

**Good luck with your AB-730 exam! 🚀**
