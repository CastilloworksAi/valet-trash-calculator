#!/usr/bin/env python3
# Valet Trash Business Calculator
# Run this script and enter your local numbers when prompted.

def get_input(prompt, default, cast=float):
    try:
        value = input(f"{prompt} [default: {default}]: ").strip()
        return cast(value) if value else default
    except ValueError:
        print(f"  Invalid input — using default: {default}")
        return default

def run_calculator():
    print("=" * 60)
    print("  VALET TRASH BUSINESS CALCULATOR")
    print("=" * 60)
    print("Press Enter to use the default value, or type your own.\n")

    rate         = get_input("Rate per unit per month ($)", 10.00)
    wage         = get_input("Employee hourly wage ($)", 14.00)
    gas          = get_input("Gas price per gallon ($)", 3.00)
    mpg          = get_input("Vehicle MPG", 15, int)
    miles        = get_input("Miles per complex round trip", 8, int)
    units_per_hr = get_input("Units serviced per hour (2-person crew)", 120, int)
    nights       = get_input("Nights worked per week", 5, int)

    print("\nMONTHLY FIXED COSTS (press Enter to use defaults)")
    fixed_costs = {
        "PPE + bag supplies":   get_input("  PPE + bag supplies ($)", 120),
        "Commercial insurance": get_input("  Commercial insurance ($)", 280),
        "Phone/admin":          get_input("  Phone/admin ($)", 50),
    }
    fixed_total = sum(fixed_costs.values())

    scenarios = [
        ("Starter  — 1 complex",   100),
        ("Month 2  — 2 complexes", 200),
        ("Growing  — 4 complexes", 400),
        ("Hiring point",           600),
    ]

    print("\n" + "=" * 60)
    print(f"  Rate: ${rate}/unit | Wage: ${wage}/hr | Gas: ${gas}/gal")
    print("=" * 60)

    print("\nMONTHLY FIXED COSTS:")
    for k, v in fixed_costs.items():
        print(f"  {k:<28} ${v:,.0f}")
    print(f"  {'Total fixed':<28} ${fixed_total:,.0f}\n")

    for label, units in scenarios:
        monthly_revenue = units * rate
        hours_per_night = units / units_per_hr
        hours_per_month = hours_per_night * nights * 4.33
        gas_cost        = (miles * (units / 100) / mpg) * gas * nights * 4.33
        employee_cost   = hours_per_month * wage
        total_costs     = fixed_total + gas_cost + employee_cost
        net_pay         = monthly_revenue - total_costs
        effective_hr    = net_pay / hours_per_month if hours_per_month > 0 else 0

        print(f"--- {label} ({units} units) ---")
        print(f"  Monthly revenue:     ${monthly_revenue:,.0f}")
        print(f"  Hours/night:         {hours_per_night:.1f} hrs")
        print(f"  Hours/month:         {hours_per_month:.0f} hrs")
        print(f"  Employee cost:       ${employee_cost:,.0f}")
        print(f"  Gas estimate:        ${gas_cost:,.0f}")
        print(f"  Fixed costs:         ${fixed_total:,.0f}")
        print(f"  Total costs:         ${total_costs:,.0f}")
        print(f"  NET TAKE HOME:       ${net_pay:,.0f}/mo")
        print(f"  EFFECTIVE $/hr:      ${effective_hr:.2f}/hr")
        print()

    print("=" * 60)
    print("BENCHMARKS")
    print(f"  First target:                    150 units = ${150 * rate:,.0f}/mo")
    print(f"  Break even with employee:        ~120 units")
    print(f"  Hiring point (owner steps back): 500+ units")
    print("=" * 60)

if __name__ == "__main__":
    run_calculator()
