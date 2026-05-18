# Valet Trash Business Calculator

A Python script that models profitability scenarios for starting and scaling a valet trash business.

## What it does

Runs four growth scenarios — from a single apartment complex up to the point where you hire a manager — and calculates:

- Monthly revenue
- Labor costs
- Fuel costs
- Fixed overhead (insurance, supplies, admin)
- Net take-home pay and effective hourly rate

## How to use

1. Open `valet_calc.py`
2. Adjust the variables at the top to match your local market:
   - `RATE_PER_UNIT` — what you charge per unit per month
   - `EMPLOYEE_WAGE` — your local hourly rate
   - `GAS_PER_GALLON` — current local gas price
3. Run it:

```bash
python3 valet_calc.py
```

## Requirements

Python 3.6+. No external libraries needed.
