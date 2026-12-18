import pygame
import math
import random
import sys

pygame.init()

# =========================
# CÀI ĐẶT MÀN HÌNH
# =========================
W, H = 1000, 700
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Happy Birthday - Bé Iu ❤️")

clock = pygame.time.Clock()

WHITE = (255, 255, 255)
PINK = (255, 125, 180)
PURPLE = (170, 100, 255)
GOLD = (255, 210, 90)
BG = (13, 10, 32)

font_big = pygame.font.SysFont("arial", 65, bold=True)
font_mid = pygame.font.SysFont("arial", 38, bold=True)
font_small = pygame.font.SysFont("arial", 25)

# =========================
# HỆ THỐNG HẠT
# =========================
PARTICLE_COUNT = 900
particles = []

for i in range(PARTICLE_COUNT):
    particles.append({
        "x": random.randint(0, W),
        "y": random.randint(0, H),
        "vx": 0,
        "vy": 0,
        "color": random.choice([
            PINK, PURPLE, GOLD, WHITE
        ])
    })


def text_points(text, font, y):
    surface = font.render(text, True, WHITE)
    rect = surface.get_rect(center=(W // 2, y))

    points = []

    for x in range(0, surface.get_width(), 3):
        for yy in range(0, surface.get_height(), 3):
            if surface.get_at((x, yy)).a > 100:
                points.append((
                    rect.left + x,
                    rect.top + yy
                ))

    random.shuffle(points)
    return points


def set_text_targets(text, font, y):
    points = text_points(text, font, y)

    return [
        points[i % len(points)]
        for i in range(PARTICLE_COUNT)
    ]


def move_particles(targets):
    for i, p in enumerate(particles):
        tx, ty = targets[i]

        dx = tx - p["x"]
        dy = ty - p["y"]

        p["vx"] += dx * 0.045
        p["vy"] += dy * 0.045

        p["vx"] *= 0.82
        p["vy"] *= 0.82

        p["x"] += p["vx"]
        p["y"] += p["vy"]

        pygame.draw.circle(
            screen,
            p["color"],
            (int(p["x"]), int(p["y"])),
            random.choice([2, 2, 3])
        )


# =========================
# TẠO HẠT HÌNH BÁNH KEM 3D
# =========================
cake_points = []

for i in range(PARTICLE_COUNT):
    angle = random.uniform(0, math.tau)

    layer = random.choice([0, 1, 2])

    radius = [125, 105, 82][layer]
    height = [0, 55, 110][layer]

    r = random.uniform(radius * 0.75, radius)

    x = math.cos(angle) * r
    z = math.sin(angle) * r
    y = height + random.uniform(0, 40)

    cake_points.append((x, y, z))


def project(x, y, z):
    global rotation

    # Xoay bánh theo góc nhìn
    rx = x * math.cos(rotation) - z * math.sin(rotation)
    rz = x * math.sin(rotation) + z * math.cos(rotation)

    scale = 350 / (350 + rz + 250)

    sx = W // 2 + rx * scale
    sy = 400 - y * scale + rz * 0.15

    return int(sx), int(sy)


# =========================
# VẼ BÁNH KEM 3D
# =========================
def draw_cake():
    # Ba tầng bánh
    layers = [
        (125, 0, 45, (255, 125, 180)),
        (105, 55, 45, (255, 185, 210)),
        (82, 110, 40, (255, 220, 230))
    ]

    for radius, height, thick, color in layers:

        top = []
        bottom = []

        for i in range(65):
            a = math.tau * i / 64

            x = math.cos(a) * radius
            z = math.sin(a) * radius

            top.append(project(x, height + thick, z))
            bottom.append(project(x, height, z))

        # Mặt bên
        for i in range(64):
            pygame.draw.polygon(
                screen,
                color,
                [
                    top[i],
                    top[i + 1],
                    bottom[i + 1],
                    bottom[i]
                ]
            )

        # Mặt trên
        pygame.draw.polygon(screen, (255, 225, 235), top)

    # Nến
    for x in [-35, 0, 35]:
        a = project(x, 150, 0)
        b = project(x, 190, 0)

        pygame.draw.line(screen, GOLD, a, b, 7)

        flame = project(x, 200, 0)

        pygame.draw.circle(
            screen,
            (255, 180, 50),
            flame,
            7
        )

    # Trang trí quả dâu
    for x, z in [(-55, 0), (55, 0), (0, -55)]:
        pos = project(x, 150, z)

        pygame.draw.circle(
            screen,
            (230, 30, 90),
            pos,
            10
        )


# =========================
# VẼ HỘP QUÀ
# =========================
gift_rect = pygame.Rect(380, 280, 240, 220)


def draw_gift():
    # Bóng
    pygame.draw.ellipse(
        screen, (65, 40, 90),
        (350, 485, 300, 45)
    )

    # Thân hộp
    pygame.draw.rect(
        screen, (210, 45, 110),
        (390, 350, 220, 150),
        border_radius=12
    )

    # Nắp hộp
    pygame.draw.rect(
        screen, (255, 90, 155),
        (375, 320, 250, 45),
        border_radius=10
    )

    # Dải ruy băng
    pygame.draw.rect(
        screen, GOLD,
        (480, 320, 40, 180)
    )

    pygame.draw.rect(
        screen, GOLD,
        (390, 350, 220, 25)
    )

    # Nơ
    pygame.draw.ellipse(
        screen, GOLD,
        (440, 280, 65, 45)
    )

    pygame.draw.ellipse(
        screen, GOLD,
        (495, 280, 65, 45)
    )

    pygame.draw.circle(
        screen, (255, 240, 160),
        (500, 305), 13
    )


# =========================
# TRẠNG THÁI CHƯƠNG TRÌNH
# =========================
state = 0
start_time = pygame.time.get_ticks()

rotation = 0
dragging = False
last_mouse_x = 0

text1 = set_text_targets(
    "CHUC MUNG SINH NHAT", font_mid, 280
)

text2 = set_text_targets(
    "BE IU <3", font_big, 350
)

message = [
    "CHUC MUNG SINH NHAT BE IU ❤️",
    "Chuc be tuoi moi that nhieu niem vui.",
    "Luon xinh tuoi, hanh phuc va binh an.",
    "Cam on be da den ben anh.",
    "Mong chung ta se co that nhieu ky niem",
    "dep cung nhau. Anh yeu be nhieu lam! ❤️"
]


def draw_background():
    screen.fill(BG)

    # Sao lấp lánh
    for i in range(65):
        x = (i * 173 + pygame.time.get_ticks() // 35) % W
        y = (i * 97) % H

        pygame.draw.circle(
            screen,
            (100, 80, 145),
            (x, y),
            1
        )


def draw_button(text, rect):
    pygame.draw.rect(
        screen, (180, 70, 145),
        rect, border_radius=18
    )

    pygame.draw.rect(
        screen, (255, 190, 220),
        rect, 2, border_radius=18
    )

    label = font_mid.render(text, True, WHITE)
    screen.blit(label, label.get_rect(center=rect.center))


arrow_rect = pygame.Rect(450, 580, 100, 60)

# =========================
# VÒNG LẶP CHÍNH
# =========================
running = True

while running:

    clock.tick(60)
    now = pygame.time.get_ticks()

    draw_background()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Nhấn chuột
        if event.type == pygame.MOUSEBUTTONDOWN:

            mx, my = event.pos

            if state == 2 and gift_rect.collidepoint(mx, my):
                state = 3

            elif state == 3 and arrow_rect.collidepoint(mx, my):
                state = 4

            elif state == 5:
                dragging = True
                last_mouse_x = mx

        if event.type == pygame.MOUSEBUTTONUP:
            dragging = False

        # Xoay bánh bằng chuột
        if event.type == pygame.MOUSEMOTION:
            if dragging and state == 5:
                dx = event.pos[0] - last_mouse_x
                rotation += dx * 0.012
                last_mouse_x = event.pos[0]

        # Xoay bằng bàn phím
        if event.type == pygame.KEYDOWN:
            if state == 5:
                if event.key == pygame.K_LEFT:
                    rotation -= 0.15
                if event.key == pygame.K_RIGHT:
                    rotation += 0.15

    # =========================
    # GIAI ĐOẠN 1: CHỮ SINH NHẬT
    # =========================
    if state == 0:

        move_particles(text1)

        if now - start_time > 4500:
            state = 1
            start_time = now

    # =========================
    # GIAI ĐOẠN 2: BÉ IU
    # =========================
    elif state == 1:

        move_particles(text2)

        if now - start_time > 4000:
            state = 2

    # =========================
    # GIAI ĐOẠN 3: HỘP QUÀ
    # =========================
    elif state == 2:

        draw_gift()

        title = font_mid.render(
            "Co mot mon qua danh cho be!",
            True, PINK
        )

        screen.blit(
            title,
            title.get_rect(center=(W // 2, 200))
        )

        hint = font_small.render(
            "Nhan vao hop qua de mo ❤️",
            True, WHITE
        )

        screen.blit(
            hint,
            hint.get_rect(center=(W // 2, 550))
        )

    # =========================
    # GIAI ĐOẠN 4: LỜI CHÚC
    # =========================
    elif state == 3:
        title = font_big.render(
            "Happy Birthday!",
            True, PINK
        )

        screen.blit(
            title,
            title.get_rect(center=(W // 2, 180))
        )

        for i, line in enumerate(message):
            color = GOLD if i == 0 else WHITE

            txt = font_small.render(
                line, True, color
            )

            screen.blit(
                txt,
                txt.get_rect(
                    center=(W // 2, 280 + i * 43)
                )
            )

        draw_button("➜", arrow_rect)

    # =========================
    # GIAI ĐOẠN 5: HẠT TẠO BÁNH KEM
    # =========================
    elif state == 4:

        progress = min(
            (now - start_time) / 3500, 1
        ) if start_time == now else min(
            (now - start_time) / 3500, 1
        )

        # Chuyển các hạt thành hình bánh
        for i, p in enumerate(particles):

            x, y, z = cake_points[i]
            tx, ty = project(x, y, z)

            p["x"] += (tx - p["x"]) * 0.045
            p["y"] += (ty - p["y"]) * 0.045

            pygame.draw.circle(
                screen,
                p["color"],
            )