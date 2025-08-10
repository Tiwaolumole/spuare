import turtle #importing turtle
turtle.Screen().bgcolor("blue")
turtle.Screen().setup(200,350)
square = turtle.Turtle() #defined variable


num_sides = 4 #Variable
side_lenght = 70
angle = 360.0 / num_sides

#Iterate loop for nuber of sides
for i in range(num_sides):
    square.forward(side_lenght)
    square.right(angle)

turtle.done()