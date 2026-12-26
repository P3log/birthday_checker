# Birthday Checker
by P3log

## Summary
1. [Description](#1-description)
2. [Installation](#2-installation)
3. [Run the program](#3-run-the-program)
4. [Extra tip](#4-extra-tip)

## 1.Description
**Birthday checker** is a Python3 application develped to provide a reminder on birthdays. It was designed for Linux systems.
Uses one external library: Curses (not included in the Windows version of Python)

## 2. Installation
### 2.1 Extract the project
```bash
git clone https://github.com/P3log/birthday_checker.git
```

### 2.2 Fill the database
- Create a csv file in the project, e.g. "calendar.csv"
- Fill it with the birthday dates you want to be remembered :-)
- Rules for the database:
    - One line = one person
    - Template of a line: `<NAME>;<SURNAME>;<BIRTHDAY DATE>`
    - Template of a birthday date: `dd/mm/yyyy`

## 3. Run the program
In the project repository, open a terminal and run the following command:
```bash
python3 main.py [DATABASE FILE NAME]
```

## 4. Extra tip
You can combine this application to a scheduled task in order to run this program daily, which can be pretty useful not to have to think in running the task :-)

## 5. I am using windows, can I run this application ?
This application has not been designed for Windows so there would be some details to modify for a Windows system before it is compatible.