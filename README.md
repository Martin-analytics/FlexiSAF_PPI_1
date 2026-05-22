# User Profile Manager

## Project Description
This is a reusable Python script that interactively collects a user’s profile information, validates inputs, saves the profile into a `profile.json` file, and can also read and display the saved profile.

The project demonstrates Object-Oriented Programming (OOP), input validation, file handling, and JSON in Python.

---

## Features

- Collects user profile data interactively:
  - Name
  - Age
  - Email
  - Phone number

- Validates all inputs:
  - Name must not be empty or numeric
  - Age must be between 10 and 120
  - Email must contain "@" and "."
  - Phone number must contain only digits

- Saves data to a JSON file (`profile.json`) using pretty formatting (indentation)

- Loads saved profile from JSON file

- Displays formatted profile in the terminal

---

## How It Works

1. The program prompts the user to enter their profile details.
2. Each input is validated before being accepted.
3. Once all valid inputs are collected:
   - The data is saved into `profile.json`
   - The profile is displayed in a readable format on the terminal

---


---

## How to Run

1. Ensure Python 3 is installed on your system.

2. Run the script:

```bash
python deliverable_1.py
```

3. Follow the prompts in the terminal to input your details.

## Example Output
Enter your name:
John Doe

Enter your age:
25

Enter your email address:
john@example.com

Enter your phone number:
08012345678

===== USER PROFILE =====
Name: John Doe
Age: 25
Email: john@example.com
Phone: 08012345678

## Notes
Invalid inputs will prompt the user to re-enter correct values.
The JSON file is overwritten each time the program runs.
The project is designed for learning and can be extended easily.
