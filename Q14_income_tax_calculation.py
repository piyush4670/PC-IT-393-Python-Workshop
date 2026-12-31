gross_income = float(input("Enter gross annual income: "))

# Apply standard deduction
taxable_income = max(0, gross_income - 75000)

# Tax calculation using slab rates
tax = 0
lower_limit = 0

slabs = [
    (400000, 0.00),
    (800000, 0.05),
    (1200000, 0.10),
    (1600000, 0.15),
    (2000000, 0.20),
    (2400000, 0.25)
]

for upper_limit, rate in slabs:
    if taxable_income > lower_limit:
        amount = min(taxable_income, upper_limit) - lower_limit
        tax += amount * rate

    lower_limit = upper_limit

# Tax above 24 lakh
if taxable_income > 2400000:
    tax += (taxable_income - 2400000) * 0.30

# Apply rebate
rebate = 0
if taxable_income <= 1200000:
    rebate = min(tax, 60000)

tax_after_rebate = tax - rebate

# Apply 4% Education Cess
cess = tax_after_rebate * 0.04
net_tax = tax_after_rebate + cess

# Calculate net income
net_income = gross_income - net_tax

print("\nTaxable Income:", taxable_income,
      "| Calculated Tax:", tax,
      "| Net Income:", net_income)
