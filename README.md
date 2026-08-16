# Student Portal

A simple student portal project developed as part of the Git lab activity.

## Prerequisites

- Git
- C++ compiler
- Linux/macOS terminal

## Compilation

Compile the program using:

```bash
g++ main.cpp -o main
```

## Running the Program

Run the compiled program:

```bash
./main
```
## Project Structure

```text
student-portal/
├── main.cpp
├── README.md
└── .gitignore
```
## Expected Output

The program displays a welcome message, greets the developer,
and calculates the sum of two numbers.

Features
1. Login

The Login module handles basic user authentication.

Branch:

feature/login

Implemented features:

Login module structure
Username validation
Password validation
Login error handling

Commit sequence:

Create login module structure
Add username validation to login
Add password validation to login
Improve login validation errors
2. Profile

The Profile module manages student information.

Branch:

feature/profile

Implemented features:

Student profile module
Student profile fields
Profile display
Profile validation

Commit sequence:

Create student profile module
Add student profile fields
Add profile display functionality
Improve profile validation
3. Dashboard

The Dashboard module provides an overview of student information.

Branch:

feature/dashboard

Implemented features:

Dashboard module
Dashboard summary information
Dashboard navigation
Improved dashboard output

Commit sequence:

Create student dashboard module
Add dashboard summary information
Add dashboard navigation
Improve dashboard output
4. Settings

The Settings module manages student preferences.

Branch:

feature/settings

Implemented features:

Settings module
Student preference settings
Settings display
Settings validation

Commit sequence:

Create settings module
Add student preference settings
Add settings display functionality
Improve settings validation
Branch Workflow

Each feature was developed independently using a dedicated feature branch.

main
 │
 ├── feature/login
 │      └── Merge into main
 │
 ├── feature/profile
 │      └── Merge into main
 │
 ├── feature/dashboard
 │      └── Merge into main
 │
 └── feature/settings
        └── Merge into main

The feature branches were merged into main after completing their respective implementations.