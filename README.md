# Password Strength Checker

A Python-based tool to evaluate the strength of your passwords. This project provides both a Graphical User Interface (GUI) and a Command-Line Interface (CLI) to check passwords against various criteria, assigning a score and providing actionable feedback to improve security.

## Features

- **Dual Modes**: Run as a desktop GUI app or a terminal CLI tool.
- **Accurate Scoring**: Calculates a strength score (up to 13 points) based on length, complexity, and character variety.
- **Visual Feedback**: The GUI changes color (Red -> Green) to indicate password strength (Very Weak to Strong).
- **Detailed Suggestions**: Provides specific feedback on how to make the password stronger (e.g., "Add special characters", "Make it longer").

## Requirements

- Python 3.x
- `tkinter` (Standard Python GUI library, usually included with Python)

## Installation

1.  Clone this repository or download the source code.
2.  Navigate to the project directory:
    ```bash
    cd "Password Strength"
    ```

## Usage

### 1. Graphical User Interface (GUI)

Launch the desktop application for a visual experience.

```bash
python gui_app.py
```

- Enter a password in the input field.
- Click **Check Strength** or press **Enter**.
- View the score, strength rating, and specific feedback.

### 2. Command-Line Interface (CLI)

Run the tool directly in your terminal.

```bash
python password_checker.py
```

- Type a password when prompted.
- The tool will output the score, strength, and improvements list.
- Type `q` to quit the application.

## Project Structure

- `gui_app.py`: The main entry point for the GUI application.
- `password_checker.py`: The entry point for the CLI version.
- `utils/`: Folder containing helper logic (e.g., scoring algorithms).

## License

This project is open-source.
