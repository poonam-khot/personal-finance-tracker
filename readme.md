# Personal Finance Calculator

A command-line Python application that analyzes monthly income and expenses, and measures progress toward a savings goal.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Requirements](#requirements)
- [Usage](#usage)
- [Example](#example)
- [Calculations](#calculations)
- [Edge Case Handling](#edge-case-handling)
- [Roadmap](#roadmap)
- [Author](#author)

## Overview

The program prompts for personal income, recurring expenses and a savings target, then prints a consolidated financial summary. It uses only core Python, covering user input, type conversion, arithmetic operations and formatted console output.

## Features

- **Income analysis:** salary, annual bonus (distributed monthly) and side income
- **Expense tracking:** rent, food, transport, utilities and entertainment
- **Savings insights:** monthly and annual savings, savings gap and time to reach the goal
- **Ratios:** rent, food, savings and expense percentages of income
- **Breakdowns:** approximate weekly and daily income and expenses
- **Input validation:** rejects text, negative values, empty names and zero goal months
- **Safe edge cases:** handles zero income, overspending and goals already met

## Requirements

- Python 3
- No external libraries

## Usage

Clone or download this repository, then run the following from the project folder:

```bash
python finance_calculator.py
```

Enter numeric values without commas or currency symbols. Invalid entries are asked again.

## Example

**Sample input**

| Field | Value |
|---|---|
| Monthly salary | 50000 |
| Annual bonus | 60000 |
| Monthly side income | 5000 |
| Total monthly expenses (five categories) | 30000 |
| Current savings | 50000 |
| Target savings | 200000 |
| Months to reach goal | 12 |

**Selected output**

```text
Monthly Income: 60000.00
Monthly Expenses: 30000.00
Monthly Savings: 30000.00
Savings Percentage: 50.00 %
Required Monthly Savings: 12500.00
Estimated Months: 5
```

## Calculations

| Metric | Formula |
|---|---|
| Monthly income | salary + (annual bonus / 12) + side income |
| Monthly savings | monthly income − monthly expenses |
| Savings gap | target savings − current savings (minimum 0) |
| Required monthly savings | savings gap / goal months |
| Estimated months | savings gap / monthly savings, rounded up |

Weekly figures assume 4 weeks per month; daily figures assume 30 days.

## Edge Case Handling

| Situation | Result |
|---|---|
| Total income is zero | Percentages show `N/A` |
| Expenses equal or exceed income, goal not met | Goal is reported as not reachable |
| Current savings meet the target | Goal is reported as achieved |

## Roadmap

- Export summaries to a file
- Add expense categories chosen by the user

## Author

**Poonam Khot**
[GitHub](https://github.com/poonam-khot) · [LinkedIn](https://linkedin.com/in/poonam-khot-8b323337b)
