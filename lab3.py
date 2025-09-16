import math
# Function 1 (30): Convert the given polar coordinates (r,θ) to Cartesian coordinates (x,y). 
# This function should take the polar coordinates (r,θ) and return Cartesian coordinates (x,y).
def polar_to_cartesian(r, theta):
    x = r*math.cos(math.radians(theta))
    y = r*math.sin(math.radians(theta))
    return (round(x,5),round(y,5))
r = float(input("Enter your value for the radius"))
theta = float(input("Enter your value of theta."))
print(f"The coordinates {r, theta} in the polar plane represent the coordinates {polar_to_cartesian(r,theta)} in the cartesian plane.")

# Function 2(30): Convert Cartesian coordinates (x,y) to polar coordinates (r,θ).
# This function should take the Cartesian coordinates (x,y) as input and return the polar coordinates (r,θ).
def cartesian_to_polar(x, y):
    r = math.sqrt(x**2+y**2)
    theta = math.atan(math.degrees(y/x))
    return (round(r,5),round(theta,5))
x = float(input("Enter your value for x"))
y = float(input("Enter your value for y"))
print(f"The coordinates {x,y} in the cartesian plane represent the coordinates {cartesian_to_polar(x,y)}in the polar plane.")


# Function 3 (40): Calculate the position of pendulum for (A, f, ϕ, t).
# This function should take (A, f, ϕ, t) as input and return the position value x.
def pendulum_position(A, f, phi, t):
    w = 2*math.pi*f
    x = A*math.cos(w*t+ math.radians(phi))
    return x 


A = float(input("Enter your value for A"))
f = float(input("Enter your value for f"))
phi = float(input("Enter your value for phi"))
t = float(input("Enter your value for t"))
print(f"When t is {t}, the value of x is {pendulum_position(A, f, phi, t)}")

    