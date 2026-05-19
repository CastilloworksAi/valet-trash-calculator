# Valet Trash Business Calculator

A Python tool that models profitability scenarios for starting and scaling a valet trash business. Enter your local market numbers and it calculates revenue, costs, and take-home pay across four growth stages.

## Features

- Interactive prompts — no code editing required
- Models 4 growth scenarios from startup to hiring point
- Calculates labor, fuel, and fixed costs per scenario
- Shows net take-home pay and effective hourly rate
- Fully customizable to any local market

## How to use

```bash
python3 valet_calc.py
```

You'll be prompted to enter your local numbers — or just press Enter to use the built-in defaults:

```
============================================================
  VALET TRASH BUSINESS CALCULATOR
============================================================
Press Enter to use the default value, or type your own.

Rate per unit per month ($) [default: 10.0]:
Employee hourly wage ($) [default: 14.0]:
Gas price per gallon ($) [default: 3.0]:
...
```

## Sample output

```
--- Starter  — 1 complex (100 units) ---
  Monthly revenue:     $1,000
  Hours/night:         0.8 hrs
  Hours/month:         17 hrs
  Employee cost:       $244
  Gas estimate:        $69
  Fixed costs:         $450
  Total costs:         $763
  NET TAKE HOME:       $237/mo
  EFFECTIVE $/hr:      $13.65/hr

--- Hiring point (600 units) ---
  Monthly revenue:     $6,000
  Hours/night:         5.0 hrs
  Hours/month:         108 hrs
  Employee cost:       $1,463
  Gas estimate:        $416
  Fixed costs:         $450
  Total costs:         $2,329
  NET TAKE HOME:       $3,671/mo
  EFFECTIVE $/hr:      $33.97/hr
```

## Requirements

Python 3.6+. No external libraries needed.

## License

MIT — free to use, modify, and share.
