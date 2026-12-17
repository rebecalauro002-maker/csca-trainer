# CSCA Trainer (Maths & Physics)

A command-line study tool for the **CSCA Maths and Physics** exams (official 2025 syllabus modules). It tracks your performance locally, automatically prioritizes your weak areas, simulates timed mock exams, and includes optional AI tutoring powered by Anthropic's Claude.

## Features

- **Smart Practice (Spaced/Weakness-Weighted):** Dynamically weights questions based on topic accuracy and individual question streaks—new and missed questions appear more often.
- **Topic-by-Topic Practice:** Drill specific modules across Maths and Physics.
- **Mistake Review:** Dedicated mode to redo every question you got wrong on your last attempt.
- **Timed Mock Exams:** Simulates real exam pacing (75 seconds per question / 60 minutes per 48 questions) with hidden feedback until the end.
- **Progress Dashboard:** View accuracy percentages and ASCII progress bars for each syllabus module.
- **Built-in Glossary:** Quick reference for 25 key Maths and Physics terms.
- **Optional AI Features (Claude):**
  - Generate 5 new multiple-choice questions targeting your weakest topic and save them to your local question bank.
  - Get step-by-step explanations when you miss a question.
  - Open-ended AI tutor chat.

## Syllabus Modules Covered

**Maths**
- Sets and inequalities
- Functions, sequences, derivatives
- Geometry and algebra
- Probability and statistics

**Physics**
- Mechanics
- Electromagnetism
- Thermodynamics
- Optics
- Modern physics

## Requirements

- **Python 3.8+** (standard library only for all core features)
- **Optional (for AI features):** `anthropic` Python package + an `ANTHROPIC_API_KEY` environment variable

## Installation

1. Clone the repository:
   ```bash
   git clone [https://github.com/](https://github.com/)<your-username>/<your-repo-name>.git
   cd <your-repo-name>
