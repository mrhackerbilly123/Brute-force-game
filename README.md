# 🔑 Password Guessing Game (Python)

A simple Python terminal game where the user tries to guess a password with limited hints.  
This project helps build understanding of loops, conditions, and user interaction.

---

## 📌 Overview

This script creates a password guessing game with:

- Unlimited attempts
- Hint system after multiple failures
- Input validation for user responses

You use this to practice logic building and control flow in Python.

---

## ⚙️ Features

- Tracks number of attempts
- Provides hints at specific attempt thresholds
- Validates user input (YES/NO)
- Uses functions for cleaner structure

---

## 🛠️ How It Works

- A fixed password is set in the code
- User enters guesses in a loop
- Each guess increases the attempt counter
- If the guess is correct:
  - The program ends
  - Displays number of attempts
- If incorrect:
  - User is prompted to try again

### Hint System

- After **5 attempts**
  - User can request first hint
- After **10 attempts**
  - User can request easier hint

---

## ▶️ Usage

### 1. Run the script
```bash
python game.py
