# Simple Interest Calculator

A small Python program that calculates simple interest based on the principal amount, annual interest rate, and time in years.

## Formula

The program uses the simple interest formula:

`SI = (P × R × T) / 100`

Where:
- `P` is the principal amount.
- `R` is the annual interest rate (in percent).
- `T` is the time period (in years).
- `SI` is the simple interest.

The total amount is calculated as:

`Total Amount = Principal + Simple Interest`

## Requirements

- Python 3

No external libraries are required.

## How to run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python main.py
```

4. Enter the principal amount, annual interest rate, and time in years when prompted.

## Example

For a principal of `1000`, an annual rate of `5`, and a time period of `2` years:

- Simple interest: `100.00`
- Total amount: `1100.00`

## Input validation

The program checks that the inputs are numeric and are not negative.
