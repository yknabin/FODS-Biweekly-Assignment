def salary_tax_system():
    gross = float(input("Enter gross salary (£): "))
 
    tax = 0.0
    remaining = gross
 
    if remaining <= 12_500:
        tax += 0
    else:
        taxable_in_band = min(remaining, 50_000) - 12_500
        tax += 0  
 
        if gross > 12_500:
            band2_amount = min(gross, 50_000) - 12_500
            tax += band2_amount * 0.20
 
        if gross > 50_000:
            band3_amount = min(gross, 125_000) - 50_000
            tax += band3_amount * 0.40
 
        if gross > 125_000:
            band4_amount = gross - 125_000
            tax += band4_amount * 0.45
 
    net_salary = gross - tax
 
    print("\nSalary & Tax Breakdown")
    print("-" * 30)
    print(f"Gross Salary : £{gross:,.2f}")
    print(f"Tax Payable  : £{tax:,.2f}")
    print(f"Net Salary   : £{net_salary:,.2f}")
 