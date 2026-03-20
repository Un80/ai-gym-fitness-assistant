def diet_advice(weight, goal):

    if goal == "lose":
        return {
            "plan": "Low carb high protein",
            "foods": ["Eggs", "Chicken", "Oats", "Salad"]
        }

    if goal == "gain":
        return {
            "plan": "High protein high calories",
            "foods": ["Rice", "Milk", "Banana", "Peanut Butter"]
        }

    return {
        "plan": "Balanced Diet",
        "foods": ["Vegetables", "Dal", "Fruits"]
    }