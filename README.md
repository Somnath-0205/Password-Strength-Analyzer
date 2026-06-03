# Password Strength Analyzer

## Overview

Password Strength Analyzer is a Python-based cybersecurity project that evaluates the strength of a password using common security rules.

The program checks:

* Minimum password length
* Uppercase letters
* Lowercase letters
* Numbers
* Special characters
* Common weak passwords

It also provides suggestions to help users create stronger passwords.

## Features

* Detects weak, medium, and strong passwords
* Checks for uppercase and lowercase characters
* Checks for numbers and special characters
* Detects commonly used passwords
* Provides password improvement suggestions
* Simple command-line interface

## Technologies Used

* Python 3
* Regular Expressions (`re` module)

## How It Works

The program assigns a score based on the password's security characteristics. The final score is used to classify the password as:

* Weak Password
* Medium Password
* Strong Password

If any security requirement is missing, the program suggests improvements.

## Installation

1. Clone the repository:
   git clone <repository-url>

2. Navigate to the project folder:
   cd Password-Strength-Analyzer

3. Run the program:
   python password_strength_analyzer.py

## Example

Input:
Password123

Output:

* Add a special character
  Score: 4/5
  Medium Password

## Future Improvements

* Password entropy calculation
* Password breach checking
* Graphical User Interface (GUI)
* Password generation feature

## Author

Somnath Bera
B.Tech CSE (Cybersecurity & Forensics)
