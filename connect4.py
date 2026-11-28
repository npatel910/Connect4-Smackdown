
import turtle
import random
import math
import time

ROWS = 6
COLS = 7
SIZE = 66

FONT = "Arial"

LEFT = -231
BOTTOM = -198
TOP = 198

NAMES = {
    1: "THE BEAST",
    2: "THE TITAN"
}

COLORS = {
    1: "#ed384d",
    2: "#3189ff"
}

board = [[0 for c in range(COLS)] for r in range(ROWS)]

current_player = 1
selected_col = 3
game_over = False
animating = False
winner = 0
winning_cells = []

red_score = 0
blue_score = 0
draw_score = 0
round_number = 1



comments = [
    "THE CROWD IS GOING WILD!",
    "SOMEBODY CALL THE REFEREE!",
    "WHAT AN INCREDIBLE MOVE!",
    "THAT WAS PERSONAL!",
    "THE CHAMPIONSHIP IS ON THE LINE!",
    "HE DID NOT SEE THAT COMING!",
    "ABSOLUTE CHAOS IN THE ARENA!",
    "THE REFEREE LOOKS CONFUSED!",
    "THIS IS GETTING OUT OF HAND!",
    "BRO THINKS HE IS THE CHAMPION!",
    "THE CROWD WANTS A REMATCH!",
    "WHAT A DEVASTATING MOVE!",
    "HE IS COOKING!",
    "SOMEONE CHECK HIS CONTROLLER!"
]

screen = turtle.Screen()
screen.title("CONNECT 4: Wrestling Smackdown")
screen.setup(1100, 800)
screen.bgcolor("#0c1018")
screen.tracer(0)

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)
pen.penup()

selector = turtle.Turtle()
selector.hideturtle()
selector.speed(0)
selector.penup()

animation = turtle.Turtle()
animation.hideturtle()
animation.speed(0)
animation.penup()


def rectangle(x, y, width, height, color, artist=pen):
    artist.penup()
    artist.goto(x, y)
    artist.setheading(0)
    artist.color(color)
    artist.pendown()
    artist.begin_fill()

    for i in range(2):
        artist.forward(width)
        artist.left(90)
        artist.forward(height)
        artist.left(90)

    artist.end_fill()
    artist.penup()


def outline(x, y, width, height, color, thickness=2, artist=pen):
    artist.goto(x, y)
    artist.setheading(0)
    artist.color(color)
    artist.pensize(thickness)
    artist.pendown()

    for i in range(2):
        artist.forward(width)
        artist.left(90)
        artist.forward(height)
        artist.left(90)

    artist.penup()
    artist.pensize(1)


def text(x, y, message, size, color, style="bold", artist=pen):
    artist.goto(x, y)
    artist.color(color)
    artist.write(message, align="center", font=(FONT, size, style))


def circle(x, y, size, color, artist=pen):
    artist.goto(x, y)
    artist.dot(size, color)


def line(x1, y1, x2, y2, color, thickness=3, artist=pen):
    artist.goto(x1, y1)
    artist.color(color)
    artist.pensize(thickness)
    artist.pendown()
    artist.goto(x2, y2)
    artist.penup()
    artist.pensize(1)


def polygon(points, color, artist=pen):
    artist.goto(points[0])
    artist.color(color)
    artist.pendown()
    artist.begin_fill()

    for point in points[1:]:
        artist.goto(point)

    artist.goto(points[0])
    artist.end_fill()
    artist.penup()



def draw_belt(x, y, artist=pen):

    rectangle(x - 40, y - 10, 80, 20, "#101318", artist)

    circle(x - 28, y, 14, "#e9be4f", artist)
    circle(x + 28, y, 14, "#e9be4f", artist)

    rectangle(x - 20, y - 15, 40, 30, "#e9be4f", artist)
    outline(x - 20, y - 15, 40, 30, "#a77b27", 2, artist)

    text(x, y - 10, "CHAMP", 9, "#101318", artist=artist)


def draw_wrestler(x, y, player, pose="normal", artist=pen):

    color = COLORS[player]

    if player == 1:
        skin = "#dba575"
        hair = "#583e29"
    else:
        skin = "#eec094"
        hair = "#24242c"

    line(x - 15, y - 70, x - 25, y - 105, color, 20, artist)
    line(x + 15, y - 70, x + 25, y - 105, color, 20, artist)

    rectangle(x - 40, y - 117, 26, 16, "#101318", artist)
    rectangle(x + 14, y - 117, 26, 16, "#101318", artist)

    circle(x - 35, y - 10, 38, skin, artist)
    circle(x + 35, y - 10, 38, skin, artist)

    polygon([
        (x - 33, y),
        (x + 33, y),
        (x + 25, y - 75),
        (x - 25, y - 75)
    ], color, artist)

    polygon([
        (x - 20, y - 5),
        (x, y - 35),
        (x + 20, y - 5),
        (x + 8, y - 45),
        (x - 8, y - 45)
    ], "#ffffff", artist)

    if pose == "victory":

        line(x - 35, y - 10, x - 60, y + 40, skin, 18, artist)
        line(x + 35, y - 10, x + 60, y + 40, skin, 18, artist)

        circle(x - 60, y + 40, 22, skin, artist)
        circle(x + 60, y + 40, 22, skin, artist)

    else:

        line(x - 37, y - 12, x - 50, y - 48, skin, 19, artist)
        line(x + 37, y - 12, x + 50, y - 48, skin, 19, artist)

        circle(x - 50, y - 48, 22, skin, artist)
        circle(x + 50, y - 48, 22, skin, artist)

        rectangle(x - 58, y - 42, 16, 12, "#101318", artist)
        rectangle(x + 42, y - 42, 16, 12, "#101318", artist)

    rectangle(x - 12, y, 24, 25, skin, artist)

    circle(x, y + 42, 64, skin, artist)
    circle(x - 31, y + 40, 15, skin, artist)
    circle(x + 31, y + 40, 15, skin, artist)

    if player == 1:

        polygon([
            (x - 32, y + 48),
            (x - 35, y + 68),
            (x - 18, y + 63),
            (x - 10, y + 82),
            (x + 5, y + 65),
            (x + 20, y + 78),
            (x + 33, y + 55)
        ], hair, artist)

    else:

        rectangle(x - 29, y + 53, 58, 17, hair, artist)
        rectangle(x - 26, y + 68, 52, 7, hair, artist)

    if pose == "knockout":

        text(x - 12, y + 32, "X", 14, "#101318", artist=artist)
        text(x + 12, y + 32, "X", 14, "#101318", artist=artist)

        circle(x, y + 18, 12, "#743f33", artist)

    else:

        line(x - 22, y + 48, x - 7, y + 42, "#101318", 4, artist)
        line(x + 22, y + 48, x + 7, y + 42, "#101318", 4, artist)

        circle(x - 12, y + 37, 7, "#101318", artist)
        circle(x + 12, y + 37, 7, "#101318", artist)

        circle(x, y + 28, 8, "#c98e64", artist)

        rectangle(x - 12, y + 12, 24, 9, "#743f33", artist)
        rectangle(x - 10, y + 17, 20, 4, "#ffffff", artist)

    rectangle(x - 27, y - 66, 54, 12, "#101318", artist)

    if pose == "victory":
        draw_belt(x, y - 60, artist)


def draw_title():

    rectangle(-310, 285, 620, 70, "#101318")

    text(4, 301, "SMACKDOWN", 40, "#454b59", "bold italic")
    text(0, 305, "SMACKDOWN", 40, "#ffffff", "bold italic")

    text(0, 270, "CONNECT 4 CHAMPIONSHIP", 16, "#e9be4f")

    line(-300, 265, 300, 265, "#e9be4f", 3)


def draw_button(x, y, width, height, label, color):

    rectangle(x + 4, y - 4, width, height, "#101318")
    rectangle(x, y, width, height, color)
    outline(x, y, width, height, "#ffffff", 1)

    text(x + width / 2, y + 9, label, 12, "#ffffff")


def draw_scoreboard():

    for player, x in [(1, -380), (2, 380)]:

        color = COLORS[player]

        if player == 1:
            score = red_score
        else:
            score = blue_score

        rectangle(x - 115, -215, 230, 440, "#151c28")
        outline(x - 115, -215, 230, 440, color, 3)
        rectangle(x - 115, 215, 230, 10, color)

        text(x, 187, NAMES[player], 20, color, "bold italic")
        text(x, 166, "SUPERSTAR", 10, "#8c9bae")

        pose = "normal"

        if game_over and winner != 0:
            if winner == player:
                pose = "victory"
            else:
                pose = "knockout"

        draw_wrestler(x, 65, player, pose)

        text(x, -82, "CHAMPIONSHIPS", 11, "#8c9bae")
        text(x, -127, f"{score:02}", 33, "#e9be4f")

        if current_player == player and not game_over:

            rectangle(x - 95, -162, 190, 28, color)
            text(x, -157, "IN THE RING!", 12, "#ffffff")

        else:

            rectangle(x - 95, -162, 190, 28, "#293344")
            text(x, -157, "STANDBY", 12, "#8c9bae")

        if player == 1:

            text(x, -185, "A / D - MOVE", 11, "#ffffff")
            text(x, -205, "W / S - DROP", 11, "#ffffff")

        else:

            text(x, -185, "LEFT / RIGHT - MOVE", 10, "#ffffff")
            text(x, -205, "UP / DOWN - DROP", 10, "#ffffff")

    draw_button(-485, -270, 210, 38, "NEW MATCH", "#ed384d")
    draw_button(275, -270, 210, 38, "RESET CHAMPIONSHIPS", "#3189ff")

    text(-380, -295, f"MATCH: {round_number:02}", 14, "#e9be4f")
    text(380, -295, f"DRAWS: {draw_score:02}", 14, "#e9be4f")


def draw_piece(x, y, player, highlight=False, artist=pen):

    circle(x, y, 59, "#465b76", artist)
    circle(x, y - 1, 54, "#0e1724", artist)

    if player == 0:
        return

    color = COLORS[player]

    if highlight:
        circle(x, y, 62, "#e9be4f", artist)

    circle(x, y - 2, 52, "#101318", artist)
    circle(x, y, 50, color, artist)

    if player == 1:
        shine = "#ff8291"
        letter = "B"
    else:
        shine = "#81baff"
        letter = "T"

    circle(x, y, 42, shine, artist)
    circle(x, y, 36, color, artist)

    text(x, y - 12, letter, 19, "#ffffff", "bold italic", artist)


def draw_ring():

    rectangle(LEFT + 7, BOTTOM - 10, COLS * SIZE, ROWS * SIZE, "#101318")
    rectangle(LEFT, BOTTOM, COLS * SIZE, ROWS * SIZE, "#293c56")
    outline(LEFT, BOTTOM, COLS * SIZE, ROWS * SIZE, "#8298b4", 3)

    for row in range(ROWS):
        for col in range(COLS):

            x = LEFT + SIZE / 2 + col * SIZE
            y = TOP - SIZE / 2 - row * SIZE

            draw_piece(x, y, board[row][col], (row, col) in winning_cells)

    rectangle(-245, -225, 490, 23, "#182231")
    outline(-245, -225, 490, 23, "#e9be4f", 2)

    for x in [-250, 250]:

        rectangle(x - 6, -225, 12, 65, "#8a9db8")
        circle(x, -160, 16, "#e9be4f")

    for y in [-201, -210, -219]:
        line(-250, y, 250, y, "#ed384d", 3)

    for col in range(COLS):

        x = LEFT + SIZE / 2 + col * SIZE

        text(x, TOP + 3, str(col + 1), 10, "#8c9bae")


def draw_selector():

    selector.clear()

    if game_over or animating:
        return

    x = LEFT + SIZE / 2 + selected_col * SIZE

    color = COLORS[current_player]

    polygon([
        (x - 18, TOP + 45),
        (x + 18, TOP + 45),
        (x + 18, TOP + 30),
        (x + 28, TOP + 30),
        (x, TOP + 17),
        (x - 28, TOP + 30),
        (x - 18, TOP + 30)
    ], color, selector)


def draw_status():

    if game_over:
        if winner != 0:
            status = NAMES[winner] + " WINS!"
            color = "#e9be4f"
        else:
            status = "DOUBLE KNOCKOUT!"
            color = "#ffffff"
    else:
        status = NAMES[current_player] + "'S TURN"
        color = COLORS[current_player]

    text(0, -263, status, 22, color, "bold italic")

    text(0, -320, "R: NEW MATCH | C: RESET | ESC: QUIT",
         11, "#8c9bae")


def draw_game():

    pen.clear()
    selector.clear()


    draw_title()
    draw_scoreboard()
    draw_ring()
    draw_status()
    draw_selector()

    screen.update()


def check_win(player):

    global winning_cells

    directions = [
        (0, 1),
        (1, 0),
        (1, 1),
        (1, -1)
    ]

    for row in range(ROWS):
        for col in range(COLS):

            if board[row][col] != player:
                continue

            for dr, dc in directions:

                cells = []

                for i in range(4):

                    r = row + dr * i
                    c = col + dc * i

                    if (
                        0 <= r < ROWS
                        and 0 <= c < COLS
                        and board[r][c] == player
                    ):
                        cells.append((r, c))

                    else:
                        break

                if len(cells) == 4:
                    winning_cells = cells
                    return True

    return False


def victory_animation(player):

    global animating

    animating = True
    loser = 3 - player

    selector.clear()

    rectangle(-320, -145, 640, 300, "#101318", animation)
    outline(-320, -145, 640, 300, "#e9be4f", 3, animation)

    text(0, 110, "FINISHING MOVE!", 29, "#e9be4f",
         "bold italic", animation)

    screen.update()
    time.sleep(0.5)

    if player == 1:
        winner_x = -100
        loser_x = 100
        direction = 1

    else:
        winner_x = 100
        loser_x = -100
        direction = -1

    for frame in range(25):

        animation.clear()

        rectangle(-320, -145, 640, 300, "#101318", animation)
        outline(-320, -145, 640, 300, "#e9be4f", 3, animation)

        text(0, 110, "FINISHING MOVE!", 29, "#e9be4f",
             "bold italic", animation)

        draw_wrestler(winner_x, 0, player, "victory", animation)

        fly_x = loser_x + direction * frame * 17
        fly_y = math.sin(frame / 25 * math.pi) * 95

        draw_wrestler(fly_x, fly_y, loser, "knockout", animation)

        if frame < 10:

            text(loser_x, 82, "K.O.!", 24, "#e9be4f",
                 "bold italic", animation)

        screen.update()

        time.sleep(0.035)

    particles = []

    for i in range(100):

        particles.append([
            random.randint(-510, 510),
            random.randint(100, 550),
            random.choice([
                "#e9be4f",
                "#ed384d",
                "#3189ff",
                "#ffffff"
            ]),
            random.randint(5, 13)
        ])

    for frame in range(40):

        animation.clear()

        rectangle(-320, -145, 640, 300, "#101318", animation)
        outline(-320, -145, 640, 300, "#e9be4f", 3, animation)

        text(0, 110, "NEW CHAMPION!", 32, "#e9be4f",
             "bold italic", animation)

        draw_wrestler(0, 0, player, "victory", animation)

        text(0, -140, NAMES[player], 20, COLORS[player],
             "bold italic", animation)

        for particle in particles:

            x, y, color, speed = particle

            rectangle(x, y, 6, 8, color, animation)

            particle[1] -= speed

        screen.update()

        time.sleep(0.025)

    time.sleep(0.5)

    animation.clear()


def drop_piece(col):

    global current_player
    global selected_col
    global game_over
    global winner
    global red_score
    global blue_score
    global draw_score
    global animating

    if game_over or animating:
        return

    if not 0 <= col < COLS:
        return

    selected_col = col

    for row in range(ROWS - 1, -1, -1):

        if board[row][col] == 0:

            board[row][col] = current_player

            if check_win(current_player):

                winner = current_player
                game_over = True
                animating = True

                if winner == 1:
                    red_score += 1
                else:
                    blue_score += 1

                draw_game()
                victory_animation(winner)

            elif all(board[0][c] != 0 for c in range(COLS)):

                game_over = True
                draw_score += 1

            else:

                current_player = 3 - current_player

            animating = False
            draw_game()
            return

def move_left(player):

    global selected_col

    if game_over or animating:
        return

    if current_player != player:
        return

    if selected_col > 0:

        selected_col -= 1

        draw_selector()
        screen.update()


def move_right(player):

    global selected_col

    if game_over or animating:
        return

    if current_player != player:
        return

    if selected_col < COLS - 1:

        selected_col += 1

        draw_selector()
        screen.update()


def keyboard_drop(player):

    if game_over or animating:
        return

    if current_player != player:
        return

    drop_piece(selected_col)


def restart():

    global board
    global current_player
    global selected_col
    global game_over
    global winner
    global winning_cells
    global round_number

    if animating:
        return

    if game_over:
        round_number += 1

    board = [[0 for c in range(COLS)] for r in range(ROWS)]

    current_player = 1
    selected_col = 3
    game_over = False
    winner = 0
    winning_cells = []

    animation.clear()

    draw_game()


def reset_score():

    global red_score
    global blue_score
    global draw_score
    global round_number
    global game_over

    if animating:
        return

    red_score = 0
    blue_score = 0
    draw_score = 0
    round_number = 1
    game_over = False

    restart()


def handle_click(x, y):

    if animating:
        return

    if -485 <= x <= -275 and -270 <= y <= -232:
        restart()
        return

    if 275 <= x <= 485 and -270 <= y <= -232:
        reset_score()
        return

    if LEFT <= x < LEFT + COLS * SIZE:

        if BOTTOM <= y <= TOP + 45:

            col = int((x - LEFT) // SIZE)

            drop_piece(col)


def quit_game():

    if not animating:
        screen.bye()


def player1_left():
    move_left(1)


def player1_right():
    move_right(1)


def player1_drop():
    keyboard_drop(1)


def player2_left():
    move_left(2)


def player2_right():
    move_right(2)


def player2_drop():
    keyboard_drop(2)


def column1():
    drop_piece(0)


def column2():
    drop_piece(1)


def column3():
    drop_piece(2)


def column4():
    drop_piece(3)


def column5():
    drop_piece(4)


def column6():
    drop_piece(5)


def column7():
    drop_piece(6)


draw_game()

screen.onclick(handle_click)

screen.onkey(player1_left, "a")
screen.onkey(player1_right, "d")
screen.onkey(player1_drop, "w")
screen.onkey(player1_drop, "s")

screen.onkey(player1_left, "A")
screen.onkey(player1_right, "D")
screen.onkey(player1_drop, "W")
screen.onkey(player1_drop, "S")

screen.onkey(player2_left, "Left")
screen.onkey(player2_right, "Right")
screen.onkey(player2_drop, "Up")
screen.onkey(player2_drop, "Down")

screen.onkey(restart, "r")
screen.onkey(restart, "R")

screen.onkey(reset_score, "c")
screen.onkey(reset_score, "C")

screen.onkey(quit_game, "Escape")

screen.onkey(column1, "1")
screen.onkey(column2, "2")
screen.onkey(column3, "3")
screen.onkey(column4, "4")
screen.onkey(column5, "5")
screen.onkey(column6, "6")
screen.onkey(column7, "7")

screen.listen()

turtle.done()
