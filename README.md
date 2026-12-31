# P-30 — Python 30 Projects

A hands-on learning repository for building 30 practical Python projects, starting with beginner programs and gradually moving into desktop and web applications.

The goal is to learn by building: understand the problem, write the code, test it, explain it, and improve it.

## Project 01 — Calculator

The first project currently includes:

- Command-line calculator in `calculator.py`
- Tkinter desktop interface in `desktop.py`
- Flask web application in `web/`
- Automated tests in `tests/`

Supported operations: addition, subtraction, multiplication, and division. Division by zero and unsupported operators are handled with clear errors.

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/AJAY-247/P-30.git
cd P-30
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use:

```powershell
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 3. Run a version of the calculator

Command line:

```bash
python calculator.py
```

Desktop:

```bash
python desktop.py
```

Web:

```bash
pip install -r requirements.txt
python web/app.py
```

Then open http://127.0.0.1:5000 in your browser.

### 4. Run tests

```bash
python -m pytest
```

## 30-project roadmap

The roadmap below is the intended learning sequence. A project is marked complete only after its implementation and tests have been reviewed.

| # | Project | Focus |
|---:|---|---|
| 01 | Calculator | Functions, conditions, CLI, Tkinter, Flask |
| 02 | Number Guessing Game | Loops and random numbers |
| 03 | Rock Paper Scissors | Conditions and random choices |
| 04 | To-Do List | Lists and dictionaries |
| 05 | Password Generator | Strings and secure randomness |
| 06 | Quiz Application | Collections, loops and scoring |
| 07 | Unit Converter | Functions and arithmetic |
| 08 | Factorial Finder | Loops and recursion |
| 09 | Fibonacci Series | Iteration and sequences |
| 10 | Prime Number Checker | Loops and number logic |
| 11 | Palindrome Checker | Strings |
| 12 | Word Counter | Text processing |
| 13 | Text Analyzer | Dictionaries and strings |
| 14 | Contact Book | Structured data |
| 15 | File Organizer | File-system basics |
| 16 | CSV Data Reader | CSV processing |
| 17 | Student Record Manager | CRUD and data storage |
| 18 | Expense Tracker | Data modelling |
| 19 | Persistent To-Do List | JSON and file handling |
| 20 | Folder Organizer | Automation |
| 21 | GUI Calculator | Tkinter |
| 22 | Notepad Application | GUI and file handling |
| 23 | Student Management System | CRUD application |
| 24 | Expense Tracker GUI | Desktop UI |
| 25 | Inventory Management System | Records and validation |
| 26 | Habit Tracker | Dates and persistence |
| 27 | Weather Application | APIs and JSON |
| 28 | PDF Merger | Document processing |
| 29 | Full Stack Folder Organizer | Flask and web UI |
| 30 | Full Stack Project Manager | Full-stack application |

## Repository structure

```text
P-30/
├── calculator.py
├── desktop.py
├── requirements.txt
├── tests/
└── web/
    ├── app.py
    ├── static/
    └── templates/
```

New projects will be added in clearly named folders as the repository grows.

## Development workflow

For every project:

1. Write a real-life problem statement.
2. Identify inputs, processing, outputs and requirements.
3. Plan the solution with pseudocode.
4. Build a working Python version.
5. Add a desktop or web interface when appropriate.
6. Test normal, invalid and edge-case inputs.
7. Document setup, usage and concepts in a project README.
8. Commit the working changes to Git.

## Tools

- Python
- VS Code
- Tkinter
- Flask
- HTML, CSS and JavaScript
- SQLite, JSON and CSV (as projects require)
- Git and GitHub
- pytest

---

**Learning in public, one project at a time.**
