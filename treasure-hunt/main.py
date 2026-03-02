from turtle import *
import os 

# Target Area
target_x = 50
target_y = 40
target_range = 30   # How close they need to be


# Function to Check Hit (returns a boolean)
def hit_target(x, y):
    return abs(x - target_x) < target_range and abs(y - target_y) < target_range

# write your pseudocode below

os.system('cls||clear')
speed(1)
bgcolor("white") 
shape("turtle")
penup()

# introduction 
print("Welcome to Tracy's Treasure Hunt!\n---")
print("Can you find her gold doubloon??")

# x and y coordinates
x = int(input("Enter an x-coordinate: "))
y = int(input("Enter a y-coordinate: "))

# Color Feature
color1 = input("Enter a color to notify if you got it right: ")
color2 = input("Enter a color to notify if you got it wrong: ")

# Conditions
if hit_target(x, y):
    print("You hit!")
    color(color1)
    begin_fill()
    goto(x,y)
    pendown()
    circle(12.5)
    end_fill()
else: 
    print("Miss! Try again.")
    color(color2)
    begin_fill()
    goto(x,y)
    pendown()
    circle(12.5)
    end_fill()


done()