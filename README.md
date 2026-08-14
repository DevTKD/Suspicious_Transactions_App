# Suspicious Transactions - Case #001

A small Python script that reviews sample transactions and prints suspicious findings.

## Overview

This script scans a sample transaction dataset and identifies:

- high-value transactions above a threshold of `10000`
- transactions with missing `amount` values

It uses Python dictionaries, `get()`, and simple conditional logic to review the data.

## Output

The script prints:

- total transactions reviewed
- high-value findings formatted with commas and 2 decimal places
- missing-amount findings

## Requirements

- Python 3.9 or newer

## How to Run

From the project directory, run:

```bash
python main.py
```