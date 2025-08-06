import turtle
turtle.Screen().bgcolor("red")
turtle.Screen().setup(1000,1000)
polygon=turtle.Turtle()
num_sides=10
side_length=100
angle=360.0/num_sides
for i in range(num_sides):
    polygon.forward(side_length)
    polygon.right(angle)