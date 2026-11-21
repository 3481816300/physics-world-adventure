# -*- coding: utf-8 -*-
"""
生成牛顿教学 Sprite Sheet（3072x1248, 24列x6行, 每格128x208, 逻辑16x13 放大8倍, 透明背景）。
帧 index 严格对应 js/newton.js NEWTON_FRAMES：1-30（行0: 1-24；行1: 25-30）。
形态：礼服（1-9）、宇航服（11-20）、道具（21）、持板（27-28）、火箭（29-30）。
牛顿为科学先驱形象：白发蓬乱、络腮胡、燕尾礼服 / 白色宇航服。
"""
import os
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "newton.png")
LW, LH = 16, 13
SCALE = 8
CELL_W, CELL_H = 128, 208
COLS = 24

# ---------------- 调色板（按形态/帧切换） ----------------
P_DRESS = {
    "A": "#2f3b57", "a": "#1b2338", "l": "#eef1f8", "h": "#f2f4f8",
    "f": "#ffd9b8", "b": "#dfe3ec", "E": "#ffffff", "p": "#2a2a3a",
    "c": "#ffd166", "r": "#e8453c", "P": "#202a44", "k": "#141a2c",
}
P_SUIT = {
    "W": "#eef2f8", "w": "#f4f7fc", "g": "#3f5b7a", "G": "#9fe3ff",
    "m": "#7fd8ff", "E": "#ffffff", "p": "#2a2a3a", "c": "#ffd166",
    "y": "#ffd166", "P": "#3a4660", "k": "#3a4660", "A": "#c3ccdc",
}
P_ROCKET = {
    "R": "#cfd6e4", "r": "#e8453c", "w": "#9fe3ff", "a": "#8a94ab",
    "c": "#ffd166", "f": "#ff8c42", "k": "#5c6577",
}
P_APPLE = {"r": "#e8453c", "a": "#8a2a22", "g": "#5fbf6a", "k": "#6b4226"}


def hex_rgba(hexs):
    h = hexs.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 255)


def canvas_from(rows, pal):
    c = [[None] * LW for _ in range(LH)]
    for y, row in enumerate(rows):
        assert len(row) == LW, f"row {y} len={len(row)}: {row}"
        for x, ch in enumerate(row):
            if ch == ".":
                continue
            if ch in pal:
                c[y][x] = hex_rgba(pal[ch])
    return c


def copy(c):
    return [row[:] for row in c]


def paint(c, x, y, ch, pal):
    if 0 <= x < LW and 0 <= y < LH and ch in pal:
        c[y][x] = hex_rgba(pal[ch])


def vline(c, x, y0, y1, ch, pal):
    for y in range(y0, y1 + 1):
        paint(c, x, y, ch, pal)


def hline(c, y, x0, x1, ch, pal):
    for x in range(x0, x1 + 1):
        paint(c, x, y, ch, pal)


def rect(c, x0, y0, x1, y1, ch, pal):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            paint(c, x, y, ch, pal)


# ================= 礼服形态 =================
def dress_idle(pal, wave=0):
    rows = [
        "..hhhhh.........",
        ".hhhhhhhh.......",
        ".hffhhhhh.......",
        ".hfEEfhhh.......",
        ".hfppfhhh.......",
        "..fbbbff........",
        "..ccccc.........",
        "..AAAAAA........",
        "..AAlAAa........",
        "..AAlAAa........",
        "..AAAAAA........",
        "..PPPPPP........",
        "..kk..kk........",
    ]
    c = canvas_from(rows, pal)
    if wave:
        paint(c, 1, 7, "a", pal)          # 袖
        vline(c, 0, 8, 10, "a", pal)
    return c


def clear_legs(c, x0=1, x1=13):
    """清空腿部区域像素（行 9-12）。"""
    for y in range(9, 13):
        for x in range(x0, x1 + 1):
            c[y][x] = None


def dress_walk(pal, phase):
    c = dress_idle(pal)
    clear_legs(c)
    if phase == 0:      # 左腿前、右腿后抬
        rect(c, 2, 11, 4, 11, "P", pal)
        paint(c, 2, 12, "k", pal); paint(c, 3, 12, "k", pal)
        rect(c, 9, 10, 10, 11, "P", pal)
        paint(c, 9, 12, "k", pal); paint(c, 10, 12, "k", pal)
    elif phase == 1:    # 并腿
        rect(c, 3, 11, 4, 11, "P", pal)
        paint(c, 3, 12, "k", pal); paint(c, 4, 12, "k", pal)
        rect(c, 8, 11, 9, 11, "P", pal)
        paint(c, 8, 12, "k", pal); paint(c, 9, 12, "k", pal)
    elif phase == 2:    # 右腿前、左腿后抬
        rect(c, 8, 11, 10, 11, "P", pal)
        paint(c, 9, 12, "k", pal); paint(c, 10, 12, "k", pal)
        rect(c, 3, 10, 4, 11, "P", pal)
        paint(c, 3, 12, "k", pal); paint(c, 4, 12, "k", pal)
    return c


def dress_apple_hold(pal):
    c = dress_idle(pal)
    # 双手前持红苹果（身体右侧）
    rect(c, 10, 7, 11, 8, "r", pal)
    paint(c, 11, 6, "g", pal)
    paint(c, 12, 6, "a", pal)
    vline(c, 10, 9, 9, "a", pal)
    return c


def dress_apple_smell(pal):
    c = dress_idle(pal)
    # 手臂上举苹果到鼻前
    vline(c, 11, 1, 4, "a", pal)
    rect(c, 10, 2, 11, 3, "r", pal)
    paint(c, 12, 1, "a", pal)
    return c


def dress_point_sky(pal):
    c = dress_idle(pal)
    # 抬手指天：右臂垂直上举 + 指尖
    vline(c, 12, 1, 7, "a", pal)
    paint(c, 12, 0, "c", pal)
    return c


def dress_think(pal):
    c = dress_idle(pal)
    # 一手托下巴（右臂弯到脸下）
    vline(c, 11, 5, 7, "a", pal)
    paint(c, 10, 7, "a", pal)
    return c


# ================= 宇航服形态 =================
def suit_idle(pal, wave=0):
    rows = [
        "..wwwwww........",
        ".wwwwwwww.......",
        ".wwggggww.......",
        ".wwgGGgww.......",
        ".wwgEEgww.......",
        "..wwwwww........",
        "..WWWWWW........",
        "..WmWWmW........",
        "..WWWWWW........",
        "..WWWWWW........",
        "..WWWWWW........",
        "..WWWWWW........",
        "..kk..kk........",
    ]
    c = canvas_from(rows, pal)
    if wave == 1:
        vline(c, 12, 4, 7, "A", pal)      # 挥手
        vline(c, 13, 3, 4, "A", pal)
        paint(c, 13, 2, "c", pal)
    elif wave == 2:
        vline(c, 12, 3, 6, "A", pal)
        vline(c, 13, 3, 4, "A", pal)
        paint(c, 13, 2, "c", pal)
    return c


def suit_moon_jump(pal):
    c = suit_idle(pal)
    # 低重力跳：整体上移 + 腿收
    c.pop(0)
    c.append([None] * LW)
    clear_legs(c, x0=1, x1=13)
    rect(c, 3, 9, 6, 9, "W", pal)
    rect(c, 8, 9, 11, 9, "W", pal)
    paint(c, 3, 10, "k", pal); paint(c, 4, 10, "k", pal)
    paint(c, 8, 10, "k", pal); paint(c, 9, 10, "k", pal)
    return c


def suit_yellow_planet(pal):
    c = suit_idle(pal)
    # 手持黄色小星球
    vline(c, 12, 5, 8, "A", pal)
    paint(c, 13, 4, "y", pal)
    paint(c, 14, 5, "y", pal)
    paint(c, 13, 6, "y", pal)
    return c


def suit_walk(pal, phase):
    c = suit_idle(pal)
    clear_legs(c)
    if phase == 0:
        rect(c, 2, 11, 4, 11, "P", pal)
        paint(c, 2, 12, "k", pal); paint(c, 3, 12, "k", pal)
        rect(c, 9, 10, 10, 11, "P", pal)
        paint(c, 9, 12, "k", pal); paint(c, 10, 12, "k", pal)
    elif phase == 1:
        rect(c, 3, 11, 4, 11, "P", pal)
        paint(c, 3, 12, "k", pal); paint(c, 4, 12, "k", pal)
        rect(c, 8, 11, 9, 11, "P", pal)
        paint(c, 8, 12, "k", pal); paint(c, 9, 12, "k", pal)
    elif phase == 2:
        rect(c, 8, 11, 10, 11, "P", pal)
        paint(c, 9, 12, "k", pal); paint(c, 10, 12, "k", pal)
        rect(c, 3, 10, 4, 11, "P", pal)
        paint(c, 3, 12, "k", pal); paint(c, 4, 12, "k", pal)
    return c


def suit_clipboard(pal):
    c = suit_idle(pal)
    # 手持记录板（面前横板）
    hline(c, 6, 8, 12, "c", pal)
    hline(c, 8, 8, 12, "c", pal)
    vline(c, 8, 6, 8, "A", pal)
    vline(c, 12, 6, 8, "A", pal)
    rect(c, 9, 7, 11, 7, "P", pal)
    return c


def suit_sunglasses(pal, off=0):
    c = suit_idle(pal)
    # 墨镜：眼行变黑条
    for x in range(3, 6):
        paint(c, x, 3, "p", pal)
    if off:
        for x in range(3, 6):
            paint(c, x, 4, "p", pal)
    return c


# ================= 持板 =================
def board_pose(pal, run):
    c = dress_idle(pal)
    # 棕色记录板横置身前
    rect(c, 8, 5, 12, 8, "k", pal)      # 板框（用 k 深棕）
    rect(c, 9, 6, 11, 7, "l", pal)      # 板面
    vline(c, 8, 7, 10, "a", pal)        # 持板臂
    if run:
        clear_legs(c)
        rect(c, 2, 11, 4, 11, "P", pal)
        paint(c, 2, 12, "k", pal); paint(c, 3, 12, "k", pal)
        rect(c, 9, 10, 10, 11, "P", pal)
        paint(c, 9, 12, "k", pal); paint(c, 10, 12, "k", pal)
    return c


# ================= 火箭 =================
def rocket(pal, fired):
    rows = [
        ".....r..........",
        "....rRRr........",
        "....rRRr........",
        "...rRRRRr.......",
        "...rRRRRr.......",
        "..rRwwRRRr......",
        "..rRRRRRRr......",
        "..rRRRRRRr......",
        ".rRRRRRRRRr.....",
        ".rRRaRRaRRr.....",
        ".rRRaRRaRRr.....",
        "..a..a..a.......",
        "...c..c.........",
    ]
    c = canvas_from(rows, pal)
    if fired:
        # 点火：尾焰加强
        hline(c, 11, 4, 9, "f", pal)
        hline(c, 12, 5, 8, "c", pal)
    return c


# ================= 苹果道具（独立格） =================
def apple_item(pal):
    c = [[None] * LW for _ in range(LH)]
    # 大苹果 8x8 居中
    rect(c, 4, 2, 11, 9, "r", pal)
    paint(c, 4, 2, "a", pal); paint(c, 11, 2, "a", pal)
    paint(c, 4, 9, "a", pal); paint(c, 11, 9, "a", pal)
    paint(c, 7, 3, "g", pal); paint(c, 8, 3, "g", pal)   # 高光叶影
    vline(c, 7, 1, 1, "k", pal)                          # 梗
    paint(c, 8, 0, "g", pal); paint(c, 9, 1, "g", pal)   # 叶
    return c


# ---------------- 帧表（index -> canvas） ----------------
DRESS_PAL = {k: v for k, v in P_DRESS.items()}
SUIT_PAL = {k: v for k, v in P_SUIT.items()}
ROCKET_PAL = {k: v for k, v in P_ROCKET.items()}
APPLE_PAL = {k: v for k, v in P_APPLE.items()}


def build_frames():
    frames = {}
    frames[1] = dress_idle(DRESS_PAL)                                   # idle-dress
    frames[2] = dress_idle(DRESS_PAL)                                   # idle-dress-2（微呼吸：整体上移 1 行）
    c2 = copy(frames[2]); c2.pop(0); c2.append([None] * LW); frames[2] = c2
    frames[3] = dress_walk(DRESS_PAL, 0)                                # walk-1
    frames[4] = dress_walk(DRESS_PAL, 1)                                # walk-2
    frames[5] = dress_walk(DRESS_PAL, 2)                                # walk-3
    frames[6] = dress_apple_hold(DRESS_PAL)                             # apple-hold
    frames[7] = dress_apple_smell(DRESS_PAL)                            # apple-smell
    frames[8] = dress_point_sky(DRESS_PAL)                              # point-sky
    frames[9] = dress_think(DRESS_PAL)                                  # think
    # 10 空
    frames[11] = suit_idle(SUIT_PAL, 0)                                 # space-idle
    frames[12] = suit_idle(SUIT_PAL, 1)                                 # wave-1
    frames[13] = suit_idle(SUIT_PAL, 2)                                 # wave-2
    frames[14] = suit_moon_jump(SUIT_PAL)                               # moon-jump
    frames[15] = suit_yellow_planet(SUIT_PAL)                           # yellow-planet
    # 16 空
    frames[17] = suit_walk(SUIT_PAL, 0)                                 # space-walk
    frames[18] = suit_clipboard(SUIT_PAL)                               # clipboard
    frames[19] = suit_sunglasses(SUIT_PAL, 0)                           # sunglasses
    frames[20] = suit_sunglasses(SUIT_PAL, 1)                           # sunglasses-2
    frames[21] = apple_item(APPLE_PAL)                                  # apple-item
    # 22-26 空
    frames[27] = board_pose(DRESS_PAL, True)                            # run-board
    frames[28] = board_pose(DRESS_PAL, False)                           # stand-board
    frames[29] = rocket(ROCKET_PAL, True)                               # rocket-fire
    frames[30] = rocket(ROCKET_PAL, False)                              # rocket-up
    return frames


def render_frame(canvas):
    img = Image.new("RGBA", (LW * SCALE, LH * SCALE), (0, 0, 0, 0))
    px = img.load()
    for y in range(LH):
        for x in range(LW):
            c = canvas[y][x]
            if c is None:
                continue
            for dy in range(SCALE):
                for dx in range(SCALE):
                    px[x * SCALE + dx, y * SCALE + dy] = c
    return img


def build_sheet():
    frames = build_frames()
    sheet = Image.new("RGBA", (COLS * CELL_W, 6 * CELL_H), (0, 0, 0, 0))
    for idx, canvas in frames.items():
        img = render_frame(canvas)
        # 垂直居中：格子 208 - 内容 104 = 104 / 2 = 52
        off_y = (CELL_H - LH * SCALE) // 2
        col = (idx - 1) % COLS
        row = (idx - 1) // COLS
        sheet.paste(img, (col * CELL_W + (CELL_W - LW * SCALE) // 2, row * CELL_H + off_y), img)
    sheet.save(OUT, optimize=True)
    return OUT


if __name__ == "__main__":
    p = build_sheet()
    img = Image.open(p)
    print(f"newton: {img.size} mode={img.mode}")
    print("ALL DONE")
