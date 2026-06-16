# Difficulty Adjustment Logic

## Overview

This project implements a simple difficulty adjustment system that determines the next question difficulty based on a user's previous scores.

The goal is to dynamically adapt question difficulty while ensuring fair evaluation.

---

## Objective

Given a list of previous scores, the system returns the next difficulty level:

* Easy
* Medium
* Hard

---

## Assumptions

Since the score range was not specified in the task description, a score range of 0–100 was assumed.

Rules used:

* All last 3 scores >= 80 → Hard
* All last 3 scores <= 40 → Easy
* Otherwise → Medium
* Minimum 3 scores required

---

## Decision Logic

1. If no scores are available, return Medium.
2. If fewer than 3 scores are available, return Medium.
3. Consider only the last 3 scores.
4. If all last 3 scores are greater than or equal to 80, return Hard.
5. If all last 3 scores are less than or equal to 40, return Easy.
6. Otherwise, return Medium.

---

## Edge Cases Handled

* Empty score list
* Less than 3 scores available
* Consistent high scores
* Consistent low scores
* Mixed performance

To reduce oscillation, difficulty is determined using multiple recent scores instead of a single score.

---

## API Endpoint

### POST /difficulty

Request:

```json
{
  "scores": [90, 80, 100]
}
```

Response:

```json
{
  "next_difficulty": "hard"
}
```

---

## Simulation Test Cases

| Scores        | Expected Difficulty |
| ------------- | ------------------- |
| [90, 80, 100] | Hard                |
| [20, 30, 40]  | Easy                |
| [70, 60, 75]  | Medium              |
| [90]          | Medium              |
| []            | Medium              |

---

## Project Structure

```text
difficulty_engine/
│
├── logic.py
├── main.py
├── test_simulation.py
├── requirements.txt
└── README.md
```

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Run API

```bash
uvicorn main:app --reload
```

---

## Swagger Documentation

```text
http://127.0.0.1:8000/docs
```

---

## Run Simulation Tests

```bash
python test_simulation.py
```
