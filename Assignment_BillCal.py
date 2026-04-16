def calculate_restaurant_bill(meal_cost):
    meal_cost = float(meal_cost)
    service_charge= meal_cost * 0.10
    amount_after_service = meal_cost + service_charge
    tax_amount = amount_after_service * 0.05
    tip_amount = amount_after_service * 0.05
    total_bill = amount_after_service + tax_amount + tip_amount
    print(f"Meal Cost: {meal_cost:.2f}")
    print(f"Service Charge (10%): {service_charge:.2f}")
    print(f"Amount after Service: {amount_after_service:.2f}")
    print(f"Tax (5%): {tax_amount:.2f}")
    print(f"Tip (5%): {tip_amount:.2f}")
    print(f"Total Bill: {total_bill:.2f}")
    return total_bill

meal_cost_input = input("Enter the cost of the meal: ")
calculate_restaurant_bill(meal_cost_input)

r"""SAMPLE OUTPUT:
C:\Users\Admin\Documents\Python_Practice>py Assignment_BillCal.py
Enter the cost of the meal: 500
Meal Cost: 500.00
Service Charge (10%): 50.00
Amount after Service: 550.00
Tax (5%): 27.50
Tip (5%): 27.50
Total Bill: 605.00"""