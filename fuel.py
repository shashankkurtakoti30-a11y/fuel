def calculate_fuel_bill(fuel_type, litres, price_per_litre):
    total = round(litres * price_per_litre, 2)
    return {"fuel_type": fuel_type, "litres": litres, "total": total}
# test_fuel.py
from fuel import calculate_fuel_bill
def test_fuel_cost():
    assert calculate_fuel_bill("Petrol", 10, 102.5)["total"] == 1025.0