# Password Strength Checker

A Python-based tool to evaluate the strength of your passwords. This project provides both a Graphical User Interface (GUI) and a Command Line Interface (CLI) to check your password's score and receive feedback on how to improve it.

## Features

- **Dual Interface**: Choose between a user-friendly GUI or a quick CLI.
- **Comprehensive Scoring**: Passwords are scored (0-13) based on:
  - **Length**: Rewards longer passwords (8+ and 12+ characters).
  - **Variety**: Checks for lowercase, uppercase, digits, and symbols.
  - **Common Passwords**: Penalizes common, easily guessable passwords.
- **Detailed Feedback**: Provides specific suggestions to strengthen your password (e.g., "Add some symbols").
- **Visual Indicators**: (GUI) Color-coded strength labels (Red/Orange/Blue/Green).

## Requirements

- Python 3.x
- Tkinter (usually included with standard Python installations)

## Installation

1. Clone or download this repository.
2. Navigate to the project directory:
   ```bash
   cd "Password Strength"
   ```

## Usage

### GUI Application

To launch the graphical interface:

```bash
python gui_app.py
```

1. Enter your password in the input field.
2. Click **Check Strength** or press **Enter**.
3. View the score, strength level, and improvement suggestions.

### CLI Application

To run the command-line version:

```bash
python password_checker.py
```

1. Enter a password when prompted.
2. The tool will display the score, strength, and feedback.
3. Type `q` to quit the application.

## Project Structure

- `gui_app.py`: Main entry point for the GUI application.
- `password_checker.py`: Main entry point for the CLI application.
- `utils/scoring.py`: Contains the logic for calculating scores and generating feedback.
