# Valet Trash Business Calculator
# Adjust the variables below to match your local market.

RATE_PER_UNIT = 10.00       # $/unit/month
EMPLOYEE_WAGE = 14.00       # $/hr
GAS_PER_GALLON = 3.00       # local average
MPG = 15                    # truck estimate
MILES_PER_COMPLEX = 8       # avg round trip per property
UNITS_PER_HOUR_2_PEOPLE = 120  # 2-person crew with cart
NIGHTS_PER_WEEK = 5

scenarios = [
    ("Starter - 1 complex",   100),
    ("Month 2 - 2 complexes", 200),
    ("Growing - 4 complexes", 400),
    ("Hiring point",          600),
]

print("=" * 60)
print("VALET TRASH BUSINESS CALCULATOR")
print("=" * 60)
print(f"Rate: ${RATE_PER_UNIT}/unit/mo | Employee: ${EMPLOYEE_WAGE}/hr | Gas: ${GAS_PER_GALLON}/gal\n")

monthly_fixed = {
    "PPE + bag supplies":    120,
    "Commercial insurance":  280,
    "Phone/admin":            50,
}
fixed_total = sum(monthly_fixed.values())

print("MONTHLY FIXED COSTS:")
for k, v in monthly_fixed.items():
    print(f"  {k:<28} ${v}")
print(f"  {'Total fixed':<28} ${fixed_total}\n")

for label, units in scenarios:
    monthly_revenue = units * RATE_PER_UNIT
    hours_per_night = units / UNITS_PER_HOUR_2_PEOPLE
    hours_per_month = hours_per_night * NIGHTS_PER_WEEK * 4.33
    gas_cost = (MILES_PER_COMPLEX * (units / 100) / MPG) * GAS_PER_GALLON * NIGHTS_PER_WEEK * 4.33
    employee_cost = hours_per_month * EMPLOYEE_WAGE
    total_costs = fixed_total + gas_cost + employee_cost
    net_pay = monthly_revenue - total_costs
    effective_hourly = net_pay / hours_per_month if hours_per_month > 0 else 0

    print(f"--- {label} ({units} units) ---")
    print(f"  Monthly revenue:     ${monthly_revenue:,.0f}")
    print(f"  Hours/night:         {hours_per_night:.1f} hrs")
    print(f"  Hours/month:         {hours_per_month:.0f} hrs")
    print(f"  Employee cost:       ${employee_cost:,.0f}")
    print(f"  Gas estimate:        ${gas_cost:,.0f}")
    print(f"  Fixed costs:         ${fixed_total}")
    print(f"  Total costs:         ${total_costs:,.0f}")
    print(f"  NET TAKE HOME:       ${net_pay:,.0f}/mo")
    print(f"  EFFECTIVE $/hr:      ${effective_hourly:.2f}/hr")
    print()

print("=" * 60)
print("FIRST CONTRACT TARGET: 150-unit complex = $1,500/mo")
print("Break even on 1 employee: ~120 units")
print("Hiring point (owner steps back): 500+ units")
print("=" * 60)
