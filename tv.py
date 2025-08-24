import math

# Ask user for angle in degrees
angle_deg = float(input("Enter angle in degrees: "))

# Convert degrees to radians
angle_rad = math.radians(angle_deg)

# Calculate trigonometric values
print(f"Sine of {angle_deg}° = {math.sin(angle_rad)}")
print(f"Cosine of {angle_deg}° = {math.cos(angle_rad)}")
print(f"Tangent of {angle_deg}° = {math.tan(angle_rad)}")