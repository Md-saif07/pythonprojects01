import turtle
import time
import random

# ---------------- SETTINGS ----------------
delay = 0.11

# ---------------- SCREEN ----------------
wn = turtle.Screen()
wn.title("Ultra Real Snake 🐍")
wn.setup(700, 700)
wn.bgcolor("#000000")   # grass green
wn.tracer(0)

# ---------------- GRASS ----------------
grass = turtle.Turtle()
grass.hideturtle()
grass.speed(0)
grass.color("#000000")
grass.penup()
for _ in range(250):
    grass.goto(random.randint(-350, 350), random.randint(-350, 350))
    grass.dot(random.randint(5, 9))

# ---------------- SNAKE HEAD ----------------
head = turtle.Turtle()
head.shape("circle")
head.color("#1b5e20")
head.penup()
head.speed(0)
head.direction = "stop"

# ---------------- EYES ----------------
eye1 = turtle.Turtle()
eye2 = turtle.Turtle()
for e in (eye1, eye2):
    e.shape("circle")
    e.color("black")
    e.shapesize(0.25)
    e.penup()
    e.speed(0)

# ---------------- TONGUE ----------------
tongue = turtle.Turtle()
tongue.color("red")
tongue.width(2)
tongue.hideturtle()
tongue.speed(0)

# ---------------- FOOD (FRUITS) ----------------
food = turtle.Turtle()
food.shape("circle")
food.penup()
food.speed(0)

fruits = [
    {"color": "red", "size": 0.9},        # apple
    {"color": "yellow", "size": 0.8},     # banana
    {"color": "purple", "size": 0.85},    # grapes
    {"color": "deeppink", "size": 0.75}   # berry
]

def spawn_food():
    fruit = random.choice(fruits)
    food.color(fruit["color"])
    food.shapesize(fruit["size"])
    food.goto(random.randint(-300, 300), random.randint(-300, 300))

spawn_food()

# ---------------- BODY ----------------
segments = []
blink_timer = 0

# ---------------- CONTROLS ----------------
def up():
    if head.direction != "down":
        head.direction = "up"

def down():
    if head.direction != "up":
        head.direction = "down"

def left():
    if head.direction != "right":
        head.direction = "left"

def right():
    if head.direction != "left":
        head.direction = "right"

wn.listen()
wn.onkeypress(up, "Up")
wn.onkeypress(down, "Down")
wn.onkeypress(left, "Left")
wn.onkeypress(right, "Right")

# ---------------- MOVE ----------------
def move():
    if head.direction == "up":
        head.sety(head.ycor() + 20)
    elif head.direction == "down":
        head.sety(head.ycor() - 20)
    elif head.direction == "left":
        head.setx(head.xcor() - 20)
    elif head.direction == "right":
        head.setx(head.xcor() + 20)

# ---------------- MAIN LOOP ----------------
while True:
    wn.update()

    # Move body
    for i in range(len(segments) - 1, 0, -1):
        segments[i].goto(segments[i - 1].pos())
    if segments:
        segments[0].goto(head.pos())

    move()

    # Border collision
    if abs(head.xcor()) > 330 or abs(head.ycor()) > 330:
        time.sleep(1)
        head.goto(0, 0)
        head.direction = "stop"
        for s in segments:
            s.goto(1000, 1000)
        segments.clear()

    # Food collision
    if head.distance(food) < 20:
        spawn_food()
        seg = turtle.Turtle()
        seg.shape("circle")
        seg.color("#2e7d32")
        seg.shapesize(0.9)
        seg.penup()
        segments.append(seg)

    # Eyes follow direction
    if head.direction == "up":
        eye1.goto(head.xcor() - 5, head.ycor() + 8)
        eye2.goto(head.xcor() + 5, head.ycor() + 8)
    elif head.direction == "down":
        eye1.goto(head.xcor() - 5, head.ycor() - 8)
        eye2.goto(head.xcor() + 5, head.ycor() - 8)
    elif head.direction == "left":
        eye1.goto(head.xcor() - 8, head.ycor() + 5)
        eye2.goto(head.xcor() - 8, head.ycor() - 5)
    elif head.direction == "right":
        eye1.goto(head.xcor() + 8, head.ycor() + 5)
        eye2.goto(head.xcor() + 8, head.ycor() - 5)

    # Blinking eyes
    blink_timer += 1
    if blink_timer % 40 == 0:
        eye1.hideturtle()
        eye2.hideturtle()
    if blink_timer % 45 == 0:
        eye1.showturtle()
        eye2.showturtle()

    # Forked tongue
    tongue.clear()
    tongue.penup()
    tongue.goto(head.pos())
    tongue.pendown()

    if head.direction == "up":
        tongue.goto(head.xcor(), head.ycor() + 14)
        tongue.goto(head.xcor() - 4, head.ycor() + 18)
        tongue.penup()
        tongue.goto(head.xcor(), head.ycor() + 14)
        tongue.pendown()
        tongue.goto(head.xcor() + 4, head.ycor() + 18)

    elif head.direction == "down":
        tongue.goto(head.xcor(), head.ycor() - 14)
        tongue.goto(head.xcor() - 4, head.ycor() - 18)
        tongue.penup()
        tongue.goto(head.xcor(), head.ycor() - 14)
        tongue.pendown()
        tongue.goto(head.xcor() + 4, head.ycor() - 18)

    elif head.direction == "left":
        tongue.goto(head.xcor() - 14, head.ycor())
        tongue.goto(head.xcor() - 18, head.ycor() + 4)
        tongue.penup()
        tongue.goto(head.xcor() - 14, head.ycor())
        tongue.pendown()
        tongue.goto(head.xcor() - 18, head.ycor() - 4)

    elif head.direction == "right":
        tongue.goto(head.xcor() + 14, head.ycor())
        tongue.goto(head.xcor() + 18, head.ycor() + 4)
        tongue.penup()
        tongue.goto(head.xcor() + 14, head.ycor())
        tongue.pendown()
        tongue.goto(head.xcor() + 18, head.ycor() - 4)

    time.sleep(delay)
