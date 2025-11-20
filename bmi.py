import sys

# Check if weight and height are passed as arguments
if len(sys.argv) >= 3:
    weight = float(sys.argv[1])
    height = float(sys.argv[2])
    print("Using command-line values:")
else:
    # Default values
    weight = 60.0     # kg
    height = 1.65     # meters
    print("No input given - using default values:")

print("Weight (kg) =", weight)
print("Height (m) =", height)

# Calculate BMI
bmi = weight / (height * height)

print("Your BMI =", bmi)
