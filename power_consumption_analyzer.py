
# Power Consumption Analyzer
# Electrical Engineering Project

print("Welcome to Power Consumption Analyzer!")

power = float(input("Enter device power in Watts: "))
hours = float(input("Enter daily operating hours: "))
days = int(input("Enter number of days: "))

energy = (power * hours * days) / 1000

print("\n--- Energy Consumption Results ---")
print(f"Total Energy Consumption: {energy:.2f} kWh")

print("Calculation completed successfully!")
