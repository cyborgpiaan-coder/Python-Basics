import turtle
t = turtle.Turtle()
s =turtle.Screen()
t.color("Blue")
t.shape("turtle")
t.width(10)
s.bgcolor("White")
def up():
  t.pendown()
  t.forward(10)
def down ():
  t.pendown()
  t.backward(10)
def jump ():
  t.penup()
  t.forward(30)
def right():
  t.right(90)
def left():
  t.left(90)
s.onkey(up,"Up")
s.onkey(down,"Down")
s.onkey(jump,"space")
s.onkey(right,"Right")
s.onkey(left,"Left")
s.listen()
input()