Readme dice · MD
Copy

# Dice Probability Distribution Calculator

## Overview
This program calculates and visualizes the probability distribution when rolling M number of N-sided dice K times using Monte Carlo simulation.


## Assignment Tasks

### Task 1: Implementing the Dice Roll Function
Function `roll_dice_once(num_dice, num_sides)` simulates rolling M dice with N sides and returns the sum.

### Task 2: Simulating Multiple Rolls
Function `simulate_rolls(num_dice, num_sides, num_rolls)` performs K independent roll simulations and returns all results.

### Task 3: Calculating Probability Distribution
Function `calculate_probability_distribution(num_dice, num_sides, num_rolls)` simulates K rolls and calculates the probability of each possible sum.

### Task 4: User Interface
Interactive command-line interface that accepts user input for N (sides), M (dice), and K (simulations), then displays results in both tabular and graphical formats.

## Installation

### Prerequisites
```bash
pip install matplotlib
```

Or using requirements file:
```bash
pip install -r requirements.txt
```

## Usage

### Running the Program
```bash
python3 dice_probability.py
```

The program will prompt for three inputs:
- Number of sides on each die (N)
- Number of dice to roll (M)
- Number of simulations (K)

Example:
```
Enter number of sides on each die (N): 6
Enter number of dice to roll (M): 2
Enter number of simulations (K): 10000
```

### Running Tests
```bash
python3 test_dice_probability.py
```

## Test Coverage

The test suite includes 12 test cases:

**Normal Cases (3):**
- Single die (1d6, 100 rolls)
- Two dice (2d6, 1000 rolls)
- Custom dice (3d10, 500 rolls)

**Edge Cases (6):**
- Single roll (K=1)
- Single-sided die (3d1)
- Large sample convergence (1d6, 10000 rolls)
- Many dice (10d6)
- High-sided die (1d100)
- Minimum configuration (1d1, 1 roll)

**Error Handling (3):**
- Zero dice validation
- Zero sides validation
- Negative rolls validation


The program also generates a bar chart saved as `dice_distribution.png`.

## Features

- Input validation for all parameters
- Formatted probability tables with visual bars
- Statistical analysis (min, max, most likely sum, expected value)
- High-quality matplotlib visualizations
- Comprehensive error handling
- Object-oriented design with reproducible testing