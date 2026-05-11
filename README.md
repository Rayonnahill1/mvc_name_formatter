# Simple MVC PySide6 Name Formatter App

## Description
This is a simple desktop GUI application built using Python and PySide6. The user can enter text and either capitalize or reverse the text using buttons in the interface.

The purpose of this project is to demonstrate the Model–View–Controller (MVC) design pattern.

---

## MVC Architecture

### Model
The Model contains the logic of the application. It handles:
- Converting text to uppercase
- Reversing text strings

It does not interact with the user interface.

### View
The View was created using Qt Designer. It includes:
- A text input field (QLineEdit)
- Two buttons (Capitalize and Reverse)
- A label to display results

The View only handles the graphical interface.

### Controller
The Controller connects the View and Model. It:
- Reads input from the user
- Sends data to the Model for processing
- Updates the View with results

---

## How to Run the Application

1. Install dependencies:
pip install PySide6

2. Run the program:
python3 main.py

---

## Project Files

- view.ui (Qt Designer file)
- view.py (auto-generated UI file)
- model.py (application logic)
- controller.py (connects everything)
- main.py (runs the app)
- README.md (this file)