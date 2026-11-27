import pygame
import random
import math
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

pygame.init()

screen = pygame.display.set_mode((1000, 800))
pygame.display.set_caption("Snake & Ladder")

win_cup = pygame.image.load(str(BASE_DIR / "win_cup.png")).convert_alpha()
win_cup = pygame.transform.smoothscale(win_cup, (90, 86)) # Image Resize

game_title_font = pygame.font.SysFont(None, 40)
game_subtitle_font = pygame.font.SysFont(None, 30)

cell_font = pygame.font.SysFont(None, 25)
roll_font = pygame.font.SysFont(None, 60)
token_font = pygame.font.SysFont(None, 28)
player_box_font = pygame.font.SysFont(None, 21)

BG_COLORS = [
    (246, 166, 166),   # قرمز مرجانی
    (163, 205, 245),   # آبی آسمانی
    (168, 221, 181),   # سبز نعنایی
    (255, 229, 143),   # زرد عسلی
    (233, 231, 227)    # سفید گرم
]


TOKEN_COLORS = [
    ((140, 29, 24), (244, 67, 54), (255, 255, 255)),   # قرمز
    ((18, 61, 145), (37, 99, 235), (255, 255, 255)),   # آبی
    ((92, 37, 140), (147, 51, 234), (255, 255, 255)),  # بنفش
    ((137, 80, 0), (245, 158, 11), (255, 255, 255))       # نارنجی طلایی
]

SNAKE_COLORS = [
    ((8, 126, 75),    (255, 241, 118)),  # سبز زمردی، چشم زرد
    ((116, 51, 181),  (255, 245, 157)),  # بنفش، چشم کرم
    ((209, 43, 104),  (255, 255, 255)),  # سرخابی، چشم سفید
    ((18, 97, 160),   (255, 224, 130)),  # آبی اقیانوسی، چشم طلایی
    ((211, 84, 24),   (255, 255, 255)),  # نارنجی سوخته، چشم سفید
    ((150, 45, 62),   (255, 224, 102)),  # زرشکی، چشم زرد
    ((0, 140, 149),   (255, 255, 255)),  # فیروزه‌ای، چشم سفید
    ((153, 83, 43),   (255, 241, 184)),  # قهوه‌ای مسی، چشم کرم
    ((70, 66, 189),   (255, 255, 255)),  # نیلی، چشم سفید
    ((67, 107, 33),   (255, 234, 160))   # سبز جنگلی، چشم طلایی
]


LADDER_COLORS = [
    (166, 90, 50),    # مسی
    (181, 106, 60),   # قهوه‌ای کاراملی
    (166, 63, 50),    # آجری
    (158, 103, 34),   # خردلی تیره
    (136, 75, 99),    # آلویی
    (114, 87, 165),   # بنفش خاکی
    (68, 124, 135),   # آبی دودی
    (124, 97, 60),    # قهوه‌ای چوبی
    (163, 79, 117),   # صورتی چرک
    (86, 110, 64)     # سبز زیتونی
]


SNAKE_PATH = [
    (17, 7, 20, 2),
    (62, 19, 20, 3),
    (54, 34, 20, 2),
    (87, 36, 10, 3),
    (64, 60, 20, 2),
    (93, 73, 20, 1),
    (94, 75, 10, 2),
    (98, 79, 20, 2)
]


LADDER_PATH = [
    (3, 37),
    (5, 14),
    (9, 31),
    (21, 42),
    (28, 84),
    (51, 67),
    (72, 91),
    (80, 99)
]


dice_x = 840
dice_y = 550
dice_d = 120

dice_center_x = dice_x + int(dice_d / 2)
dice_center_y = dice_y + int(dice_d / 2)


roll_x = 825
roll_y = 700
roll_w = 150
roll_h = 75
roll_button = pygame.Rect(roll_x, roll_y, roll_w, roll_h)

restart_x = 350
restart_y = 610
restart_w = 300
restart_h = 50
restart_button = pygame.Rect(restart_x, restart_y, restart_w, restart_h)

DICE_NUMBERS = [
    ((0, 0),),

    ((-1, -1), (1, 1)),

    ((-1, -1), (0, 0), (1, 1)),

    ((-1, -1), (1, 1), (-1, 1), (1, -1)),

    ((-1, -1), (1, 1), (0, 0), (-1, 1), (1, -1)),

    ((-1, -1), (1, 1), (1, 0), (-1, 0), (-1, 1), (1, -1))
]



players_name_box_x = 815
players_name_box_y = 70

players_cell_margin = [
    (-12, 12),
    (12, 12),
    (12, -12),
    (-12, -12)
]

def show_dice(number):
    if number in range(1,7):
        dice_number_tuple = DICE_NUMBERS[number - 1]

        dot_distance = dice_d // 3
        dot_radius = dice_d // 12

        for relative_x, relative_y in dice_number_tuple:
            x = dice_center_x + relative_x * dot_distance
            y = dice_center_y + relative_y * dot_distance
            pygame.draw.circle(screen, (0, 0, 150), (x, y), dot_radius)




def find_cell(x, y):
  row = 10 - (y // 80)
  
  if row % 2 == 0:
    col = 10 - (x // 80)
  else:
    col = (x // 80) + 1

  cell_number = ((row - 1) * 10) + col
  return cell_number


def generate_board_colors():
    board = []

    for row in range(10):
        current_row = []

        for col in range(10):
            forbidden = []

            # رنگ خانه سمت چپ
            if col > 0:
                forbidden.append(current_row[col - 1])

            # رنگ خانه بالایی
            if row > 0:
                forbidden.append(board[row - 1][col])

            # رنگ‌های مجاز
            available = [
                color for color in BG_COLORS
                if color not in forbidden
            ]

            current_row.append(random.choice(available))

        board.append(current_row)

    return board


def find_xy(cell_number):
    row_from_bottom = (cell_number - 1) // 10
    col_in_row = (cell_number - 1) % 10
    
    if row_from_bottom % 2 == 0:
        col = col_in_row
    else:
        col = (10 - 1) - col_in_row
    
    row_from_top = (10 - 1) - row_from_bottom
    
    x = col * 80
    y = row_from_top * 80
    
    return (x, y)

    
def find_ladder_len(start_cell, end_cell):
    ladder_start_x, ladder_start_y = find_xy(start_cell)
    ladder_end_x, ladder_end_y = find_xy(end_cell)

    dx = ladder_end_x - ladder_start_x
    dy = ladder_end_y - ladder_start_y

    return math.hypot(dx, dy)


def draw_ladder_by_cell(start_cell, end_cell, color):

    # مختصات مرکز خانه شروع و پایان
    start_x, start_y = find_xy(start_cell)
    end_x, end_y = find_xy(end_cell)

    start_x += 40
    start_y += 40
    end_x += 40
    end_y += 40

    # بردار جهت نردبان
    dx = end_x - start_x
    dy = end_y - start_y

    # طول نردبان
    length = find_ladder_len(start_cell, end_cell)

    if length == 0:
        return

    # بردار واحد عمود بر نردبان
    perp_x = -dy / length
    perp_y = dx / length

    # مشخصات ظاهری
    ladder_width = 40
    rail_thickness = 9
    step_thickness = 5

    half_width = ladder_width / 2

    # ریل اول
    rail1_start = (
        start_x + perp_x * half_width,
        start_y + perp_y * half_width
    )

    rail1_end = (
        end_x + perp_x * half_width,
        end_y + perp_y * half_width
    )

    # ریل دوم
    rail2_start = (
        start_x - perp_x * half_width,
        start_y - perp_y * half_width
    )

    rail2_end = (
        end_x - perp_x * half_width,
        end_y - perp_y * half_width
    )

    # رسم ریل‌ها
    pygame.draw.line(screen, color, rail1_start, rail1_end, rail_thickness)
    pygame.draw.line(screen, color, rail2_start, rail2_end, rail_thickness)

    # گرد کردن چهار انتهای نردبان
    radius = rail_thickness // 2

    for point in (rail1_start, rail1_end, rail2_start, rail2_end):
        pygame.draw.circle(
            screen,
            color,
            (round(point[0]), round(point[1])),
            radius
        )
        
    # تعداد پله‌ها
    steps = max(1, int(length // 48))

    for i in range(1, steps + 1):

        t = i / (steps + 1)

        # مرکز هر پله روی محور نردبان
        center_x = start_x + dx * t
        center_y = start_y + dy * t

        # دو سر پله
        x1 = center_x + perp_x * half_width
        y1 = center_y + perp_y * half_width

        x2 = center_x - perp_x * half_width
        y2 = center_y - perp_y * half_width

        pygame.draw.line(
            screen,
            color,
            (x1, y1),
            (x2, y2),
            step_thickness
        )
    

board_colors = generate_board_colors()

ladder_colors = [
    random.choice(LADDER_COLORS)
    for _ in LADDER_PATH
]

snake_colors = [
    random.choice(SNAKE_COLORS)
    for _ in SNAKE_PATH
]


def draw_snake_by_cell(head_cell, tail_cell, amplitude, waves, color):
    head_x, head_y = find_xy(head_cell)
    tail_x, tail_y = find_xy(tail_cell)

    head_y += 40
    tail_y += 40
    tail_x += 40
    head_x += 40

    dx = tail_x - head_x
    dy = tail_y - head_y

    length = math.hypot(dx, dy)

    if length == 0:
        return

    perp_x = -dy / length
    perp_y = dx / length

    points = []

    point_count = max(100, int(length))

    for i in range(point_count + 1):
        t = i / point_count

        x = head_x + dx * t
        y = head_y + dy * t

        wave = amplitude * math.sin(t * math.pi * 2 * waves)

        x += perp_x * wave
        y += perp_y * wave

        points.append((x, y, t))

    for x, y, t in points:
        if t < 0.7:
            radius = 10
        else:
            tail_t = (t - 0.7) / 0.3
            radius = 10 - 7 * tail_t

        pygame.draw.circle(screen, color[0], (x, y), round(radius)) # SNAKE BODY

    if dx > 0:
        # SNAKE LOOKING TO LEFT
        pygame.draw.ellipse(screen, color[0], (head_x - 30, head_y - 13, 40, 20)) # SNAKE HEAD
        pygame.draw.circle(screen, color[1], (head_x - 12, head_y - 7), 4) # SNAKE EYE
    else:
        # SNAKE LOOKING TO RIGHT
        pygame.draw.ellipse(screen, color[0], (head_x - 10, head_y - 13, 40, 20)) # SNAKE HEAD
        pygame.draw.circle(screen, color[1], (head_x + 12, head_y - 7), 4) # SNAKE EYE



def create_token(name, border_color, bg_color, text_color):
    token_surface = pygame.Surface((36, 36), pygame.SRCALPHA)
    pygame.draw.circle(token_surface, border_color, (18, 18), 15)
    pygame.draw.circle(token_surface, bg_color, (18, 18), 13)
    text = token_font.render(str(name), True, text_color)
    text_rect = text.get_rect(center=(18, 18))
    token_surface.blit(text, text_rect)
    return token_surface


player3_enabled = False
player4_enabled = False

player_names = ["PLAYER 1", "PLAYER 2", "PLAYER 3", "PLAYER 4"]
active_edit_input = None
replace_on_type = False
current_player_turn = 0

player_input_rects = [
    pygame.Rect(320, 270 + i * 80, 360, 50)
    for i in range(4)
]

def draw_start_screen():
    screen.fill((240, 242, 250))
    pygame.draw.rect(screen, (255, 255, 255), (250, 125, 500, 550), 0, 20)  # Center Big BOX

    # Game Title
    game_title = game_title_font.render("SNAKE & LADDER", True, (45, 55, 120))
    game_title_rect = game_title.get_rect(center=(500, 180))
    screen.blit(game_title, game_title_rect)

    # Game Subtitle
    game_subtitle = game_subtitle_font.render("PLAYER SETUP", True, (130, 130, 130))
    game_subtitle_rect = game_subtitle.get_rect(center=(500, 230))
    screen.blit(game_subtitle, game_subtitle_rect)

    # Player 1-4 field & text
    for i , j in enumerate(range(0,320, 80)):

        pygame.draw.rect(screen, (248, 249, 253), (320, j + 270, 360, 50), 0, 10)

        if active_edit_input == i:
            border_color = (45, 55, 120)
            border_width = 2
        else:
            border_color = (200, 205, 225)
            border_width = 1

        pygame.draw.rect(screen, border_color, (320, j + 270, 360, 50), border_width, 10)

        player_name = cell_font.render(player_names[i], True, (130, 130, 130))

        player_name_rect = player_name.get_rect(midleft=(335, j + 295))
        screen.blit(player_name, player_name_rect)

    # BTN Start
    pygame.draw.rect(screen, (45, 55, 120), (320, 600, 360, 50), 0, 10)

    # BTN Start Text
    start_title = game_title_font.render("START GAME", True, (255, 255, 255))
    start_title_rect = start_title.get_rect(center=(500, 625))
    screen.blit(start_title, start_title_rect)

    # Player 3, 4 checkbox
    if player3_enabled:
        pygame.draw.rect(screen, (45, 55, 120), (280, 445, 20, 20), 0, 5)
        pygame.draw.line(screen, (255, 255, 255), (284, 455), (288, 459), 2)
        pygame.draw.line(screen, (255, 255, 255), (288, 459), (296, 450), 2)
    else:
        pygame.draw.rect(screen, (90, 100, 120), (280, 445, 20, 20), 1, 5)

    if player4_enabled:
        pygame.draw.rect(screen, (45, 55, 120), (280, 525, 20, 20), 0, 5)
        pygame.draw.line(screen, (255, 255, 255), (284, 535), (288, 539), 2)
        pygame.draw.line(screen, (255, 255, 255), (288, 539), (296, 530), 2)
    else:
        pygame.draw.rect(screen, (90, 100, 120), (280, 525, 20, 20), 1, 5)
        


def draw_finished_screen():
    screen.fill((240, 242, 250))
    pygame.draw.rect(screen, (255, 255, 255), (250, 110, 500, 580), 0, 20)  # Center Big BOX

    # Win Cup .png
    win_cup_rect = win_cup.get_rect(midtop=(500, 125))
    screen.blit(win_cup, win_cup_rect)

    # Winner Title
    game_title = game_title_font.render("GAME FINISHED", True, (45, 55, 120))
    game_title_rect = game_title.get_rect(center=(500, 230))
    screen.blit(game_title, game_title_rect)

    # Winner Subtitle
    game_subtitle = game_subtitle_font.render("FINAL RANKING", True, (130, 130, 130))
    game_subtitle_rect = game_subtitle.get_rect(center=(500, 260))
    screen.blit(game_subtitle, game_subtitle_rect)
    
    for i, w in enumerate(winner_list):
        # Ranking Box
        names_box_color = (255, 248, 220) if i == 0 else (248, 249, 253)
        pygame.draw.rect(screen, names_box_color, (320, i * 80 + 300, 360, 50), 0, 10)

        # Player Token
        screen.blit(player_tokens_surface[w], (330, i * 80 + 307))

        # Player Name
        player_name = cell_font.render(players[w], True, (0, 0, 0))
        player_name_rect = player_name.get_rect(midleft=(385, i * 80 + 325))
        screen.blit(player_name, player_name_rect)

    # BTN Restart
    pygame.draw.rect(screen, (45, 55, 120), restart_button, border_radius=10)

    # BTN Restart Text
    restart = game_title_font.render("PLAY AGAIN", True, (255, 255, 255))
    restart_rect = restart.get_rect(center=restart_button.center)
    screen.blit(restart, restart_rect)


def restart_game():
    global board_colors, snake_colors, ladder_colors
    global player_names, player3_enabled, player4_enabled
    global active_edit_input, replace_on_type, current_player_turn
    global players, player_tokens_surface, player_current_cell, winner_list
    global dice_value, rolling_animate_count, rolling, game_state
    global is_moving, moves_remaining, last_move_update
    global is_climbing, ladder_from_cell, ladder_to_cell, ladder_start_time
    global is_sliding, snake_path, snake_start_time
    global move_history, turn_start_cell, turn_landing_cell, turn_event

    player_names = ["PLAYER 1", "PLAYER 2", "PLAYER 3", "PLAYER 4"]
    player3_enabled = False
    player4_enabled = False
    active_edit_input = None
    replace_on_type = False
    current_player_turn = 0
    players = []
    player_tokens_surface = []
    player_current_cell = []
    winner_list = []
    dice_value = 0
    rolling_animate_count = 0
    rolling = False
    is_moving = False
    moves_remaining = 0
    last_move_update = pygame.time.get_ticks()
    game_state = "menu"

    board_colors = generate_board_colors()

    snake_colors = [
        random.choice(SNAKE_COLORS)
        for _ in SNAKE_PATH
    ]

    ladder_colors = [
        random.choice(LADDER_COLORS)
        for _ in LADDER_PATH
    ]

    is_climbing = False
    ladder_from_cell = 0
    ladder_to_cell = 0
    ladder_start_time = 0

    is_sliding = False
    snake_path = None
    snake_start_time = 0

    move_history = []
    turn_start_cell = 1
    turn_landing_cell = 1
    turn_event = "MOVE"

clock = pygame.time.Clock()
running = True
game_state = "menu"

last_update = pygame.time.get_ticks()
dice_value = 0

rolling = False
rolling_animate_count = 0

player3_checkbox = pygame.Rect(280, 445, 20, 20)
player4_checkbox = pygame.Rect(280, 525, 20, 20)
player_tokens_surface = []
player_current_cell = [] #برای نگهداری شماره خانه فعلی
winner_list = []

is_moving = False
moves_remaining = 0
last_move_update = pygame.time.get_ticks()

is_climbing = False
ladder_from_cell = 0
ladder_to_cell = 0
ladder_start_time = 0
ladder_duration = 400

is_sliding = False
snake_path = None
snake_start_time = 0
snake_duration = 600

# Recent Moves
move_history = []

turn_start_cell = 1
turn_landing_cell = 1
turn_event = "MOVE"

history_title_font = pygame.font.SysFont(None, 21)
history_font = pygame.font.SysFont(None, 19)

start_button = pygame.Rect(320, 600, 360, 50)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if game_state == "menu":
            if event.type == pygame.TEXTINPUT and active_edit_input is not None:

                if replace_on_type:
                    player_names[active_edit_input] = ""
                    replace_on_type = False

                new_text = event.text.upper()

                if len(player_names[active_edit_input] + new_text) <= 12:
                    player_names[active_edit_input] += new_text

                    if player_names[active_edit_input].strip():
                        if active_edit_input == 2:
                            player3_enabled = True

                        elif active_edit_input == 3:
                            player4_enabled = True

            if event.type == pygame.KEYDOWN and active_edit_input is not None:

                if event.key == pygame.K_BACKSPACE:

                    if replace_on_type:
                        player_names[active_edit_input] = ""
                        replace_on_type = False
                    else:
                        player_names[active_edit_input] = player_names[active_edit_input][:-1]


            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

                if player3_checkbox.collidepoint(event.pos):
                    player3_enabled = not player3_enabled

                    if not player3_enabled:
                        player_names[2] = "PLAYER 3"

                elif player4_checkbox.collidepoint(event.pos):
                    player4_enabled = not player4_enabled

                    if not player4_enabled:
                        player_names[3] = "PLAYER 4"
                    
                elif start_button.collidepoint(event.pos):
                    for i in range(4):
                        if not player_names[i].strip():
                            player_names[i] = f"PLAYER {i + 1}"

                    players = []
                    player_tokens_surface = []
                    player_current_cell = []
                    winner_list = []

                    players.append(player_names[0])
                    players.append(player_names[1])
                    if player3_enabled : players.append(player_names[2])
                    if player4_enabled : players.append(player_names[3])

                    for i, p in enumerate(players):
                        player_tokens_surface.append(create_token(p[0], *TOKEN_COLORS[i]))
                        player_current_cell.append(1)
                        
                    game_state = "playing"

                if active_edit_input is not None:
                    if not player_names[active_edit_input].strip():
                        player_names[active_edit_input] = f"PLAYER {active_edit_input + 1}"

                active_edit_input = None
                for i, rect in enumerate(player_input_rects):
                    if rect.collidepoint(event.pos):
                        active_edit_input = i
                        replace_on_type = (player_names[i] == f"PLAYER {i + 1}")
                        break


        if game_state == "playing":
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and not rolling and not is_moving and not is_climbing and not is_sliding:
                if roll_button.collidepoint(event.pos):
                    turn_start_cell = player_current_cell[current_player_turn]
                    turn_landing_cell = turn_start_cell
                    turn_event = "MOVE"

                    rolling = True
                    last_update = pygame.time.get_ticks()


        if game_state == "finished":
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if restart_button.collidepoint(event.pos):
                    restart_game()


    if game_state == "menu":
        draw_start_screen()

    elif game_state == "playing":
        screen.fill((255, 255, 255))

        # Cells Colors
        for x in range(0,800,80):
            for y in range(0,800,80):
                color = board_colors[y // 80][x // 80]
                pygame.draw.rect(screen, color, (x, y, 80, 80))
                text = cell_font.render(str(find_cell(x, y)), True, (0, 0, 0))
                screen.blit(text, (x+5, y+5))

        # Ladders
        for i, lp in enumerate(LADDER_PATH):
            draw_ladder_by_cell(lp[0], lp[1], ladder_colors[i])

        # Snakes
        for i, sp in enumerate(SNAKE_PATH):
            draw_snake_by_cell(sp[0], sp[1], sp[2], sp[3], snake_colors[i])

        # Dice place
        pygame.draw.rect(screen, (0, 0, 150), (dice_x, dice_y, dice_d, dice_d), 5, 15)

        # Dice Numbers
        hovered = roll_button.collidepoint(pygame.mouse.get_pos())
        color = (200, 200, 255) if hovered else (230, 230, 255)
        pygame.draw.rect(screen, color, roll_button, border_radius=20)
        pygame.draw.rect(screen, (100, 100, 255), (roll_x, roll_y, roll_w, roll_h), 3, 20)

        roll_title = roll_font.render("ROLL", True, (30, 30, 255))
        roll_title_rect = roll_title.get_rect(center=(roll_x + roll_w // 2, roll_y + roll_h // 2))
        screen.blit(roll_title, roll_title_rect)

        current_time = pygame.time.get_ticks()
        if current_time - last_update >= 60 and rolling == True and rolling_animate_count < 20:
            dice_value = random.randint(1, 6)
            last_update = current_time
            rolling_animate_count += 1
        elif rolling_animate_count >= 20:
            if player_current_cell[current_player_turn] + dice_value <= 100:
                moves_remaining = dice_value
                is_moving = True
                last_move_update = pygame.time.get_ticks()

                turn_landing_cell = turn_start_cell + dice_value

            else:
                # تاس نامعتبر: مهره حرکت نمی‌کند
                move_history.insert(0, {
                    "player": current_player_turn,
                    "start": turn_start_cell,
                    "dice": dice_value,
                    "landing": turn_start_cell,
                    "end": turn_start_cell,
                    "event": "BLOCKED"
                })

                del move_history[3:]

                current_player_turn = (current_player_turn + 1) % len(players)
                while current_player_turn in winner_list and game_state == "playing":
                    current_player_turn = (current_player_turn + 1) % len(players)

            rolling_animate_count = 0
            rolling = False

        if is_moving and current_time - last_move_update >= 150 and moves_remaining > 0:
            player_current_cell[current_player_turn] += 1
            moves_remaining -= 1
            last_move_update = current_time

        turn_finished = False

        # پایان حرکت خانه‌به‌خانه
        if is_moving and moves_remaining == 0:
            is_moving = False

            # بررسی پایین نردبان
            for l in LADDER_PATH:
                if l[0] == player_current_cell[current_player_turn]:
                    ladder_from_cell = l[0]
                    ladder_to_cell = l[1]
                    ladder_start_time = current_time
                    is_climbing = True
                    turn_event = "LADDER"
                    break

            # اگر نردبانی نبود، حرکت بازیکن تمام شده
            if not is_climbing:
                turn_finished = True

        # اجرای انیمیشن نردبان
        if is_climbing:
            progress = min(
                (current_time - ladder_start_time) / ladder_duration,
                1
            )

            if progress >= 1:
                player_current_cell[current_player_turn] = ladder_to_cell
                is_climbing = False
                turn_finished = True

        # بررسی سر مار پس از پایان حرکت عادی یا نردبان
        if turn_finished:
            for s in SNAKE_PATH:
                if s[0] == player_current_cell[current_player_turn]:
                    snake_path = s
                    snake_start_time = current_time
                    is_sliding = True
                    turn_event = "SNAKE"
                    turn_finished = False
                    break

        # پایان انیمیشن سر خوردن روی مار
        if is_sliding:
            snake_progress = min(
                (current_time - snake_start_time) / snake_duration,
                1
            )

            if snake_progress >= 1:
                player_current_cell[current_player_turn] = snake_path[1]
                is_sliding = False
                turn_finished = True

        # بررسی اتفاقات بعد از پایان کامل حرکت
        if turn_finished:

            # بررسی برنده شدن
            if player_current_cell[current_player_turn] == 100:
                if current_player_turn not in winner_list:
                    winner_list.append(current_player_turn)
                    turn_event = "WINNER"

            # بررسی پایان بازی
            if len(winner_list) + 1 == len(players):
                game_state = "finished"

                last_player = list(
                    set(range(len(players))) - set(winner_list)
                )[0]

                winner_list.append(last_player)


            # ثبت گزارش نوبت کامل‌شده
            move_history.insert(0, {
                "player": current_player_turn,
                "start": turn_start_cell,
                "dice": dice_value,
                "landing": turn_landing_cell,
                "end": player_current_cell[current_player_turn],
                "event": turn_event
            })

            # فقط سه گزارش آخر نگهداری شوند
            del move_history[3:]

            # تغییر نوبت
            if game_state == "playing":
                current_player_turn = (current_player_turn + 1) % len(players)

                while current_player_turn in winner_list:
                    current_player_turn = (current_player_turn + 1) % len(players)

        show_dice(dice_value)



        for i, p in enumerate(players):
            border = 3 if current_player_turn == i else 1

            pygame.draw.rect(screen, TOKEN_COLORS[i][0], (players_name_box_x, players_name_box_y * i + 30, 170, 55), border, 8)
            screen.blit(player_tokens_surface[i], (players_name_box_x + 2, players_name_box_y * i + 40))

            text_surface = player_box_font.render(players[i], True, TOKEN_COLORS[i][0])
            screen.blit(text_surface, (players_name_box_x + 40, players_name_box_y * i + 50))

            player_x, player_y = find_xy(player_current_cell[i])

            # موقعیت انیمیشنی مهره هنگام بالا رفتن از نردبان
            if is_climbing and i == current_player_turn:
                start_x, start_y = find_xy(ladder_from_cell)
                end_x, end_y = find_xy(ladder_to_cell)

                progress = min(
                    (current_time - ladder_start_time) / ladder_duration,
                    1
                )

                player_x = start_x + (end_x - start_x) * progress
                player_y = start_y + (end_y - start_y) * progress

            # حرکت مهره روی مسیر موج‌دار بدن مار
            if is_sliding and i == current_player_turn:
                head_cell, tail_cell, amplitude, waves = snake_path

                head_x, head_y = find_xy(head_cell)
                tail_x, tail_y = find_xy(tail_cell)

                # تبدیل گوشه خانه‌ها به مرکز آن‌ها
                head_x += 40
                head_y += 40
                tail_x += 40
                tail_y += 40

                dx = tail_x - head_x
                dy = tail_y - head_y

                length = math.hypot(dx, dy)

                t = min(
                    (current_time - snake_start_time) / snake_duration,
                    1
                )

                # بردار عمود بر مسیر اصلی مار
                perp_x = -dy / length
                perp_y = dx / length

                # موج بدن مار؛ همان فرمول تابع draw_snake_by_cell
                wave = amplitude * math.sin(t * math.pi * 2 * waves)

                # مختصات مرکز مهره روی بدن مار
                snake_x = head_x + dx * t + perp_x * wave
                snake_y = head_y + dy * t + perp_y * wave

                # تبدیل به مختصات مورد استفاده در رسم مهره
                player_x = snake_x - 40
                player_y = snake_y - 40

            screen.blit(
                player_tokens_surface[i],
                (
                    player_x + 22 + players_cell_margin[i][0],
                    player_y + 22 + players_cell_margin[i][1]
                )
            )

        # ==============================
        # RECENT MOVES PANEL
        # ==============================

        history_title = history_title_font.render(
            "RECENT MOVES", True, (45, 55, 120)
        )

        history_title_rect = history_title.get_rect(center=(900, 320))
        screen.blit(history_title, history_title_rect)

        for i, record in enumerate(move_history):
            box_x = 815
            box_y = 345 + i * 65
            box_w = 170
            box_h = 55

            player_index = record["player"]
            event_name = record["event"]

            # رنگ براساس نوع اتفاق
            event_colors = {
                "MOVE": (80, 100, 140),
                "LADDER": (25, 145, 90),
                "SNAKE": (190, 55, 65),
                "BLOCKED": (170, 110, 35),
                "WINNER": (180, 130, 15)
            }

            event_color = event_colors[event_name]

            # پس‌زمینه گزارش
            pygame.draw.rect(
                screen,
                (248, 249, 253),
                (box_x, box_y, box_w, box_h),
                border_radius=8
            )

            # خط رنگی کنار گزارش
            pygame.draw.rect(
                screen,
                event_color,
                (box_x, box_y + 5, 4, box_h - 10),
                border_radius=2
            )

            # نام بازیکن
            player_text = history_font.render(
                players[player_index][:10],
                True,
                TOKEN_COLORS[player_index][0]
            )

            screen.blit(player_text, (box_x + 12, box_y + 7))

            # نوع اتفاق
            event_text = history_font.render(
                event_name,
                True,
                event_color
            )

            event_rect = event_text.get_rect(
                topright=(box_x + box_w - 7, box_y + 7)
            )

            screen.blit(event_text, event_rect)

            # مسیر حرکت
            start = record["start"]
            landing = record["landing"]
            end = record["end"]
            dice = record["dice"]

            if landing != end:
                route = f"D{dice}: {start} > {landing} > {end}"
            else:
                route = f"D{dice}: {start} > {end}"

            route_text = history_font.render(
                route,
                True,
                (90, 95, 110)
            )

            screen.blit(
                route_text,
                (box_x + 12, box_y + 32)
            )

    elif game_state == "finished":
        draw_finished_screen()

    pygame.display.flip()
    clock.tick(60)

pygame.quit()