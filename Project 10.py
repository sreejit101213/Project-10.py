print("--- Vrisha's Simple Power Calculator ---")
print("We calculate the base multiplied by itself 'n' number of times.")

# Get Base Number. We assume the user enters a valid number (like 5 or 2.5).
# Note: EOFError often occurs here if the environment doesn't provide input correctly.
base = float(input("Enter the base number (the big number): "))

# Get Exponent (n). We assume the user enters a positive whole number (like 3 or 4).
# Simplified conversion from 'int(float(...))' to 'int(...)'
exponent = int(input("Enter the power (n, a whole number): "))

# Initialize the result. We start at 1 so the multiplication works correctly.
result = 1.0

# Use a for loop to multiply the base by itself 'exponent' number of times.
# If exponent is 4, this loop runs 4 times.
for count in range(exponent):
    result = result * base

# --- Display Result ---
print("-" * 35)
print(f"CALCULATION: {base} to the power of {exponent}")
print(f"RESULT: {result}")
print("-" * 35)
