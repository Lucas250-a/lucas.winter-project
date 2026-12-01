import turtle as t
import random  # For snowfall animation

t.setup(1000, 800)
t.bgcolor("#91B3E3")
t.title("Lucas's winter project")
t.tracer(0)

pen = t.Turtle()
pen.shape("triangle")
pen.color("#000000")
pen.hideturtle()

is_flying = False
base_gx = -300
base_gy = 200
rocket_offset_y = 0

# snowman jump global variables
snowman_jumping = False
snowman_offset_y = 0

cookies_state = 0

# Snowfall global variables
snowflakes = []
num_snowflakes = 60

# Initialize snowflakes with random position and falling speed
for _ in range(num_snowflakes):
    x_pos = random.randint(-500, 500)
    y_pos = random.randint(-200, 400)
    fall_speed = random.randint(1, 3)
    snowflakes.append([x_pos, y_pos, fall_speed])


def draw_snowflakes():
    """Update positions and draw all falling snowflakes"""
    pen.color("#FFFFFF")
    for flake in snowflakes:
        # Move snowflake downward
        flake[1] -= flake[2]
        # Reset snowflake to top when it falls off screen
        if flake[1] < -400:
            flake[0] = random.randint(-500, 500)
            flake[1] = 400
            flake[2] = random.randint(1, 3)
        # Draw single snowflake dot
        pen.penup()
        pen.goto(flake[0], flake[1])
        pen.pendown()
        pen.dot(4)


def draw_center_text():
    """Draw hint text in the center of the screen"""
    pen.penup()
    pen.goto(0, 120)
    pen.color("#222222")
    pen.write("Click on an item to unlock a surprise", align="center", font=("Arial", 20, "bold"))


def cookies():
    global cookies_state
    # Fixed: use global state instead of function parameter
    a = (280, -90)
    if cookies_state == 0:
        a = (280, -90)  # left side of snowman
    else:
        a = (450, -90)  # right side of snowman

    pen.penup()
    pen.goto(a)
    pen.fillcolor("#583A0C")
    pen.begin_fill()
    pen.pendown()
    pen.circle(15)
    pen.end_fill()


def ground():
    a = (-500, -200)
    b = (500, -200)
    e = (-500, -400)
    f = (500, -400)

    pen.penup()
    pen.goto(a)
    pen.fillcolor("#EEEEEE")
    pen.begin_fill()
    pen.pendown()
    pen.goto(b)
    pen.goto(f)
    pen.goto(e)
    pen.goto(a)
    pen.end_fill()


def snow_man(offset_y=0):
    # body
    fircir = (360, -200 + offset_y)
    seccir = (360, -90 + offset_y)
    thrcir = (360, 0 + offset_y)
    # face
    lefeye = (345, 50 + offset_y)
    righeye = (375, 50 + offset_y)
    # nose
    toptri = (360, 40 + offset_y)
    leftri = (355, 35 + offset_y)
    rightri = (365, 35 + offset_y)
    # mouth
    topleft = (350, 25 + offset_y)
    topright = (370, 25 + offset_y)
    downleft = (350, 15 + offset_y)
    downrigh = (370, 15 + offset_y)

    pen.penup()
    pen.goto(fircir)
    pen.fillcolor("#EEEEEE")
    pen.begin_fill()
    pen.pendown()
    pen.circle(60)
    pen.end_fill()

    pen.penup()
    pen.goto(seccir)
    pen.fillcolor("#EEEEEE")
    pen.begin_fill()
    pen.pendown()
    pen.circle(50)
    pen.end_fill()

    pen.penup()
    pen.goto(thrcir)
    pen.fillcolor("#EEEEEE")
    pen.begin_fill()
    pen.pendown()
    pen.circle(40)
    pen.end_fill()

    pen.penup()
    pen.goto(lefeye)
    pen.fillcolor("#000000")
    pen.begin_fill()
    pen.pendown()
    pen.circle(4)
    pen.end_fill()

    pen.penup()
    pen.goto(righeye)
    pen.fillcolor("#000000")
    pen.begin_fill()
    pen.pendown()
    pen.circle(4)
    pen.end_fill()

    pen.penup()
    pen.goto(toptri)
    pen.fillcolor("#DE4121")
    pen.begin_fill()
    pen.pendown()
    pen.goto(leftri)
    pen.goto(rightri)
    pen.goto(toptri)
    pen.end_fill()

    pen.penup()
    pen.goto(topleft)
    pen.fillcolor("#000000")
    pen.begin_fill()
    pen.pendown()
    pen.goto(topright)
    pen.goto(downrigh)
    pen.goto(downleft)
    pen.goto(topleft)
    pen.end_fill()


# global state
tree_color_state = 0


def draw_tree(color_state=0):
    top_left = (0, 0)
    top_right = (80, 0)
    bot_right = (80, -200)
    bot_left = (0, -200)
    # tri1
    b1 = (-100, 0)
    c1 = (200, 0)
    d1 = (50, 150)
    # tri2
    e1 = (-100, 100)
    f1 = (200, 100)
    g1 = (50, 250)
    # choose leaf colour by state
    if color_state == 0:
        leaf_col = "#008000"
    else:
        leaf_col = "#cbf706"

    pen.penup()
    pen.goto(top_left)
    pen.fillcolor("#7A4827")
    pen.begin_fill()
    pen.pendown()
    pen.goto(top_right)
    pen.goto(bot_right)
    pen.goto(bot_left)
    pen.goto(top_left)
    pen.end_fill()

    pen.penup()
    pen.goto(c1)
    pen.fillcolor(leaf_col)
    pen.begin_fill()
    pen.pendown()
    pen.goto(b1)
    pen.goto(d1)
    pen.goto(c1)
    pen.end_fill()

    pen.penup()
    pen.goto(f1)
    pen.fillcolor(leaf_col)
    pen.begin_fill()
    pen.pendown()
    pen.goto(g1)
    pen.goto(e1)
    pen.goto(f1)
    pen.end_fill()


def rocket(offset_y=0):
    g = (base_gx, base_gy + offset_y)
    h = (-350, 100 + offset_y)
    i = (-250, 100 + offset_y)
    v = (-350, -100 + offset_y)
    w = (-250, -100 + offset_y)
    m = (-320, -100 + offset_y)
    n = (-280, -100 + offset_y)
    o = (-320, -130 + offset_y)
    l = (-300, -150 + offset_y)
    p = (-280, -130 + offset_y)
    u = (-290, -110 + offset_y)
    r = (-290, -130 + offset_y)
    s = (-310, -130 + offset_y)
    tt = (-310, -110 + offset_y)
    q = (-300, -140 + offset_y)

    pen.penup()
    pen.goto(g)
    pen.pendown()
    pen.fillcolor("#707070")
    pen.begin_fill()
    pen.goto(h)
    pen.goto(v)
    pen.goto(w)
    pen.goto(i)
    pen.goto(g)
    pen.end_fill()

    pen.penup()
    pen.goto(m)
    pen.color("#ff2222")
    pen.fillcolor("#ff2222")
    pen.begin_fill()
    pen.pendown()
    pen.goto(o)
    pen.goto(l)
    pen.goto(p)
    pen.goto(n)
    pen.end_fill()

    pen.penup()
    pen.goto(tt)
    pen.color("#ff9900")
    pen.fillcolor("#ff9900")
    pen.begin_fill()
    pen.pendown()
    pen.goto(s)
    pen.goto(q)
    pen.goto(r)
    pen.goto(u)
    pen.end_fill()

    pen.penup()
    pen.goto(i)
    pen.color("#ffffff")
    pen.pendown()
    pen.goto(h)


def rocket_fly():
    global is_flying, rocket_offset_y
    is_flying = True
    while rocket_offset_y < 600:
        rocket_offset_y += 2
        pen.clear()
        ground()
        line()
        cookies()
        draw_tree(tree_color_state)
        snow_man(snowman_offset_y)
        rocket(rocket_offset_y)
        draw_snowflakes()
        draw_center_text()
        t.update()

    wait_frame = 0
    wait_max = 120
    while wait_frame < wait_max:
        wait_frame += 1
        pen.clear()
        ground()
        line()
        cookies()
        draw_tree(tree_color_state)
        snow_man(snowman_offset_y)
        rocket(rocket_offset_y)
        draw_snowflakes()
        draw_center_text()
        t.update()

    while rocket_offset_y > 0:
        rocket_offset_y -= 2
        pen.clear()
        ground()
        line()
        cookies()
        draw_tree(tree_color_state)
        snow_man(snowman_offset_y)
        rocket(rocket_offset_y)
        draw_snowflakes()
        draw_center_text()
        t.update()

    rocket_offset_y = 0
    is_flying = False


def snowman_jump():
    global snowman_jumping, snowman_offset_y
    snowman_jumping = True
    # jump up
    while snowman_offset_y < 80:
        snowman_offset_y += 2
        pen.clear()
        ground()
        line()
        cookies()
        draw_tree(tree_color_state)
        snow_man(snowman_offset_y)
        rocket(rocket_offset_y)
        draw_snowflakes()
        draw_center_text()
        t.update()
    # fall back down
    while snowman_offset_y > 0:
        snowman_offset_y -= 3
        pen.clear()
        ground()
        line()
        cookies()
        draw_tree(tree_color_state)
        snow_man(snowman_offset_y)
        rocket(rocket_offset_y)
        draw_snowflakes()
        draw_center_text()
        t.update()
    snowman_offset_y = 0
    snowman_jumping = False


def screen_click(mx, my):
    global is_flying, snowman_jumping, tree_color_state, cookies_state
    if is_flying or snowman_jumping:
        return

    # rocket click area
    left = -350
    right = -250
    bot_y = -100 + rocket_offset_y
    top_y = 200 + rocket_offset_y
    if left <= mx <= right and bot_y <= my <= top_y:
        rocket_fly()
        return

    # snowman click area
    snow_left = 300
    snow_right = 420
    snow_bottom = -260
    snow_top = 90
    if snow_left <= mx <= snow_right and snow_bottom <= my <= snow_top:
        # Fixed: toggle cookies_state independently (not tied to tree color)
        cookies_state = 1 - cookies_state
        snowman_jump()
        return

    # christmas tree
    t_left = -100
    t_right = 200
    t_bot = -200
    t_top = 250
    if t_left <= mx <= t_right and t_bot <= my <= t_top:
        tree_color_state = 1 - tree_color_state

        pen.clear()
        ground()
        line()
        cookies()
        draw_tree(tree_color_state)
        snow_man(snowman_offset_y)
        rocket(rocket_offset_y)
        draw_snowflakes()
        draw_center_text()
        t.update()
        return


t.onscreenclick(screen_click)


def line():
    pen.penup()
    pen.goto(-500, -200)
    pen.pendown()
    pen.goto(500, -200)


pen.color("#ffffff")


def idle_update():
    """Idle animation loop: keep snow falling when no interaction runs"""
    if not is_flying and not snowman_jumping:
        pen.clear()
        ground()
        line()
        cookies()
        draw_tree(tree_color_state)
        snow_man(snowman_offset_y)
        rocket(rocket_offset_y)
        draw_snowflakes()
        draw_center_text()
        t.update()
    t.ontimer(idle_update, 20)


# Initial scene render
ground()
line()
cookies()
draw_tree(tree_color_state)
snow_man(0)
rocket(0)
draw_snowflakes()
draw_center_text()
t.update()

# Start continuous snowfall loop
idle_update()

t.done()



