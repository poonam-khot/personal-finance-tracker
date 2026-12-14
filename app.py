print('=' * 50)
print('PERSONAL FINANCE CALCULATOR')
print('=' * 50)

print('PERSONAL DETAILS')

name = input("Enter your full name: ")

monthly_sal = float(input("Enter your monthly salary: "))

annual_bonus = float(input("Enter your annual bonus: "))

side_income = float(input("Enter your monthly side income: "))

print("EXPENSE DETAILS")

rent = float(input("Enter your monthly rent: "))

food_budget = float(input("Enter your monthly food budget: "))

transport_cost = float(input("Enter your monthly transport cost: "))

monthly_utilities = float(input("Enter your monthly utilities: "))

entertainment_budget = float(input("Enter your monthly entertainment budget: "))

print("SAVINGS GOAL DETAILS")

current_savings = float(input("Enter your current savings: "))

target_savings = float(input("Enter your target savings: "))

reach_goal = int(input("Enter the number of months to reach your goal: "))

print("PROCESSING")

monthly_bonus = annual_bonus / 12

total_monthly_income = monthly_sal + monthly_bonus + side_income

total_monthly_expenses = (
    rent + food_budget + transport_cost +
    monthly_utilities + entertainment_budget
)

monthly_savings = total_monthly_income - total_monthly_expenses

annual_income = total_monthly_income * 12

annual_expenses = total_monthly_expenses * 12

annual_savings = monthly_savings * 12

rent_percentage = (rent / total_monthly_income) * 100

food_percentage = (food_budget / total_monthly_income) * 100

savings_percentage = (monthly_savings / total_monthly_income) * 100

expense_ratio = (total_monthly_expenses / total_monthly_income) * 100

savings_gap = target_savings - current_savings

required_monthly_savings = savings_gap / reach_goal

estimated_months = savings_gap / monthly_savings

weekly_income = total_monthly_income / 4

weekly_expenses = total_monthly_expenses / 4

daily_income = total_monthly_income / 30

daily_expenses = total_monthly_expenses / 30

print()
print('=' * 50)
print('PERSONAL FINANCE SUMMARY')
print('=' * 50)

print("Name:", name)

print("Monthly Income:", total_monthly_income)
print("Monthly Expenses:", total_monthly_expenses)
print("Monthly Savings:", monthly_savings)

print("Annual Income:", annual_income)
print("Annual Expenses:", annual_expenses)
print("Annual Savings:", annual_savings)

print("Rent Percentage:", rent_percentage, "%")
print("Food Percentage:", food_percentage, "%")
print("Savings Percentage:", savings_percentage, "%")
print("Expense Ratio:", expense_ratio, "%")

print("Savings Gap:", savings_gap)
print("Required Monthly Savings:", required_monthly_savings)
print("Estimated Months:", estimated_months)

print("Weekly Income:", weekly_income)
print("Weekly Expenses:", weekly_expenses)

print("Daily Income:", daily_income)
print("Daily Expenses:", daily_expenses)

print('=' * 50)