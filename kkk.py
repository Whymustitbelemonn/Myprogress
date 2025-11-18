import turtle
import time
import random


delay = 0.1

score = 0
high_score = 0

def loading():
    screen = turtle.Screen()
    screen.setup(width=600, height=600)
    screen.bgcolor("green")
    screen.title("Pixel Serpent - Loading")
    
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.color("white")
    pen.penup()
    pen.goto(0, 0)
    pen.write("Loading...", align="center", font=("Courier", 24, "bold"))
    
    time.sleep(2)  # Show loading screen for 2 seconds
    screen.clear() 
loading()

# Screen setup
window = turtle.Screen()
window.title("Pixel Serpent")
window.setup(width=600, height=600)
window.register_shape("food.gif")
window.tracer(0)

# Snake head
head = turtle.Turtle()
head.speed(0)

head.color("green")
head.penup()
head.goto(0, 0)
head.direction = "stop"

# Snake body segments list
segments = []

pen = turtle.Turtle()
pen.hideturtle()    
pen.color("black")
pen.penup()
pen.goto(0, 260)
pen.write("Score: 0  High Score: 0", align="center", font=("Courier", 24, "normal"))


# Snake food
food = turtle.Turtle()

food.penup()
food.goto(0, 100)
food.shape("food.gif")
food.speed(0)

# Functions for movement
def go_up():
    if head.direction != "down":
        head.direction = "up"


def go_down():
    if head.direction != "up":
        head.direction = "down"

        

def go_left():
    if head.direction != "right":
        head.direction = "left"

        

def go_right():
    if head.direction != "left":
        head.direction = "right"

def move():
    if head.direction == "up":
        y = head.ycor()
        head.sety(y + 20)
       
    if head.direction == "down":
        y = head.ycor()
        head.sety(y - 20)
        
    if head.direction == "left":
        x = head.xcor()
        head.setx(x - 20)
        
    if head.direction == "right":
        x = head.xcor()
        head.setx(x + 20)
        

# Keyboard bindings (should be outside of move())
window.listen()
window.onkeypress(go_up, "Up")
window.onkeypress(go_down, "Down")
window.onkeypress(go_left, "Left")
window.onkeypress(go_right, "Right")

# Main game loop
while True:
    window.update()

    # BODY COLLISION
    for segment in segments:
        if head.distance(segment) < 20:
            print("Game Over! Hit your own body.")
            time.sleep(1)
            window.bye()
        if head.xcor() > 300 or head.xcor() < -300 or head.ycor() > 300 or head.ycor() < -300:
           window.bye()
    

    # FOOD COLLISION
    if head.distance(food) < 20:

        # Move food
        x = random.randint(-290, 290)
        y = random.randint(-290, 290)
        food.goto(x, y)

        # Create new segment
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("green")
        new_segment.penup()
        segments.append(new_segment)

        # Score update
        score += 1
        if score > high_score:
            high_score = score
        pen.clear()
        pen.write("Score: {}  High Score: {}".format(score, high_score), align="center", font=("Courier", 24, "normal"))

    # MOVE SEGMENTS PROPERLY
    for i in range(len(segments)-1, 0, -1):
        # Move each segment to previous segment position
        segments[i].goto(segments[i-1].xcor(), segments[i-1].ycor())

    # Move segment 0 to head position
    if len(segments) > 0:
        segments[0].goto(head.xcor(), head.ycor())

    move()
    time.sleep(delay)