## Live Demo

[Click here to try the application](https://vbluns62mbmrce2nqevrs3.streamlit.app/)
# Number Guessing Game & Word Counter

## Project Overview
This is a beginner-friendly Python project that combines two simple applications: a Number Guessing Game and a Word Counter. It helps beginners understand Python programming concepts such as loops, functions, conditional statements, file handling, exception handling, and libraries.

## Features

### 1. Number Guessing Game
- Generates a random number between 1 and 100.
- Allows the player up to 10 attempts.
- Displays hints such as Too High and Too Low.
- Calculates the score based on incorrect guesses.
- Tracks the best score during the program session.
- Handles invalid inputs.

### 2. Word Counter
- Reads text from a sample.txt file.
- Converts text into lowercase.
- Removes punctuation.
- Counts total and unique words.
- Displays the top 10 most frequently used words.
- Handles missing files.

## Technologies Used
- Python
- Random Module
- String Module
- Collections (Counter)
- File Handling

## Scoring Rule
- Starting score: 100 points.
- 10 points are deducted for every incorrect valid guess.
- Correct guesses retain the remaining score.
- Invalid inputs and out-of-range guesses do not reduce the score.
- The highest score is maintained during the current program session.

## Project Structure

```text
Number-Guessing-Game-Word-Counter/
│
├── main.py
├── sample.txt
└── README.md
```

## How to Run

1. Install Python on your computer.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Run the following command:

```bash
python main.py
```

## Main Menu

```text
===== MAIN MENU =====
1. Play Number Guessing Game
2. Count Words in File
3. Quit
```

## Sample Output

### Number Guessing Game

```text
===== NUMBER GUESSING GAME =====
Guess a number between 1 and 100
You have 10 attempts!

Too High!
Too Low!

Congratulations! Correct guess!
Attempts: 5
Your score: 60
Best Score: 60
```

### Word Counter

```text
===== WORD COUNTER =====
Total Words: 20
Unique Words: 14

Top 10 Most Frequent Words:
python : 3
is : 3
programming : 3
```

## Learning Outcomes
- Understanding Python functions and loops.
- Working with random number generation.
- Implementing score calculation.
- Reading and processing text files.
- Using Python collections for word frequency analysis.
- Handling errors and invalid inputs.

## Author
M. Kamali

## Project Type
Python Programming Project – 02
