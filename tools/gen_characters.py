# -*- coding: utf-8 -*-
"""
生成 9 个角色 Sprite Sheet（512x256, 8列x4行, 每格64x64, 逻辑16x16, 透明背景, 硬边像素）。
帧映射：0-3 待机 / 4-9 跑步 / 10-11 跳跃 / 12-13 下落 / 14-17 攻击 / 其余透明。
九个皮肤共享比例与动画节奏，主色/材质/细节明显区分（调色板取自 js/souvenirs.js SKINS）。
"""
import os
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "assets", "sprites", "characters")
os.makedirs(OUT_DIR, exist_ok=True)

# ---------------- 调色板（与 souvenirs.js 一致） ----------------
PALETTES = {
    "boluo":   dict(body="#ff6b57", dark="#c8432f", light="#ff9b85", eye="#ffffff", pupil="#16202b", accent="#ffd166"),
    "stardust":dict(body="#6c5ce7", dark="#3e2f8f", light="#9d8fff", eye="#f4f8ff", pupil="#141b33", accent="#7fd8ff"),
    "lava":    dict(body="#ff8c42", dark="#b23c16", light="#ffb26b", eye="#fff4e2", pupil="#24150d", accent="#ffe066"),
    "deep":    dict(body="#2fa7c9", dark="#135c78", light="#6fd7ec", eye="#eafcff", pupil="#0a2233", accent="#b9f3ff"),
    "aurora":  dict(body="#4f6ef7", dark="#27337f", light="#8fb0ff", eye="#f4f8ff", pupil="#141b33", accent="#7fffe0"),
    "dawn":    dict(body="#ffb37a", dark="#b45d31", light="#ffd4a8", eye="#fff7ea", pupil="#2b1a10", accent="#ffe066"),
    "night":   dict(body="#3b4668", dark="#1b2136", light="#7684ad", eye="#eef4ff", pupil="#0d1220", accent="#9be7ff"),
    "meadow":  dict(body="#5fbf6a", dark="#2f6f3d", light="#93e39a", eye="#f4fff5", pupil="#122417", accent="#ffe066"),
    "candy":   dict(body="#ff8fae", dark="#b84a6b", light="#ffc1d2", eye="#fff8fa", pupil="#2b121c", accent="#fff3a0"),
}

# ---------------- 部件贴图（字符 -> 调色板角色） ----------------
# A=body主色 a=dark暗色 l=light高光 E=眼白 p=瞳孔 c=accent点缀 f=脸(light)
HEAD = [
    "....AAA...",
    "...AAAAA..",
    "...AAAAA..",
    "..AAAAAAA.",
    "..AAAAAAA.",
    ".AaAAAAAA.",
    ".AaAAAEff.",
    ".AaAAAppf.",
]
BODY = [
    "lBBBBBBB",
    "BBBBBBBB",
    "BBBBBBBB",
    "bBBBBBBB",
    "bbBBBBbb",
]
ARM = ["bb", "bb", "bb", "bb"]
LEG = ["PP", "PP", "PP", "PP"]

CHAR_ROLE = {
    "A": "body", "a": "dark", "l": "light", "B": "body",
    "b": "dark", "E": "eye", "p": "pupil", "c": "accent", "f": "light", "P": "dark",
}

# ---------------- 皮肤专属细节（覆盖/补充像素，accent 或 dark） ----------------
SKIN_DECOR = {
    # (x, y): 字符
    "boluo":   {(5, 8): "c", (6, 8): "c", (7, 8): "c", (8, 8): "c"},       # 金色围巾
    "stardust":{(4, 1): "c", (8, 3): "c", (6, 6): "c"},                     # 星斑
    "lava":    {(6, 0): "c", (7, 0): "c", (5, 1): "c", (9, 6): "c"},        # 火焰帽尖/火星
    "deep":    {(2, 5): "c", (2, 6): "c", (10, 5): "c", (10, 6): "c"},      # 腮鳍
    "aurora":  {(1, 4): "c", (1, 5): "c", (1, 6): "c", (6, 7): "c"},        # 飘带 + 额饰
    "dawn":    {(6, 0): "c", (7, 0): "c", (8, 0): "c"},                     # 晨光
    "night":   {(2, 5): "a", (2, 6): "a", (2, 7): "a", (3, 7): "a", (8, 2): "c"},  # 披风 + 月点
    "meadow":  {(6, 0): "c", (7, 0): "c", (5, 0): "c", (9, 1): "c"},        # 草叶
    "candy":   {(6, 0): "c", (7, 0): "c", (8, 0): "c", (5, 1): "c", (9, 1): "c"},  # 糖霜
}


def hex_rgba(hexs):
    h = hexs.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 255)


def place(canvas, x, y, rows, pal):
    """把字符行贴到 16x16 canvas（(x,y) 为左上角）。"""
    for dy, row in enumerate(rows):
        for dx, ch in enumerate(row):
            if ch == ".":
                continue
            cx, cy = x + dx, y + dy
            if not (0 <= cx < 16 and 0 <= cy < 16):
                continue
            canvas[cy][cx] = hex_rgba(pal[CHAR_ROLE[ch]])


def decorate(canvas, decor, pal):
    for (x, y), ch in decor.items():
        if 0 <= x < 16 and 0 <= y < 16:
            canvas[y][x] = hex_rgba(pal[CHAR_ROLE[ch]])


def compose_frame(pal, decor, parts):
    """parts: dict(part=(x,y) 或 None 隐藏)"""
    canvas = [[None] * 16 for _ in range(16)]
    pos = {k: (v if v is not None else (-9, -9)) for k, v in parts.items()}
    for part, (x, y) in pos.items():
        if part == "head":
            place(canvas, x, y, HEAD, pal)
        elif part == "body":
            place(canvas, x, y, BODY, pal)
        elif part in ("armL", "armR"):
            place(canvas, x, y, ARM, pal)
        elif part in ("legL", "legR"):
            place(canvas, x, y, LEG, pal)
    decorate(canvas, decor, pal)
    return canvas


def render_frame(canvas, scale=4):
    img = Image.new("RGBA", (16 * scale, 16 * scale), (0, 0, 0, 0))
    px = img.load()
    for y in range(16):
        for x in range(16):
            c = canvas[y][x]
            if c is None:
                continue
            for dy in range(scale):
                for dx in range(scale):
                    px[x * scale + dx, y * scale + dy] = c
    return img


def base_parts(shift_y=0, body_x=0):
    return {
        "head": (3 + body_x, 0 + shift_y),
        "body": (4 + body_x, 8 + shift_y),
        "armL": (2 + body_x, 8 + shift_y),
        "armR": (12 + body_x, 8 + shift_y),
        "legL": (5 + body_x, 12 + shift_y),
        "legR": (9 + body_x, 12 + shift_y),
    }


def frame_list(pal, decor):
    """生成 18 帧（0-17）。"""
    frames = []
    # ---- 待机 0-3：呼吸 + 微摆 ----
    idle_ys = [0, -1, 0, 0]
    for i, sy in enumerate(idle_ys):
        p = base_parts(shift_y=sy)
        if i == 1:
            p["armR"] = (12, 9 + sy)   # 手微抬
        if i == 3:
            p["armL"] = (2, 7 + sy)
        frames.append(compose_frame(pal, decor, p))

    # ---- 跑步 4-9：身体前倾 + 腿交替（后腿抬起、前腿落地，摆动明显）----
    run_specs = [
        {"legL": (7, 11), "legR": (8, 13), "armL": (3, 7), "armR": (11, 9)},   # 前腿高抬 / 后腿触地
        {"legL": (6, 12), "legR": (9, 13), "armL": (2, 8), "armR": (12, 8)},   # 过渡
        {"legL": (5, 12), "legR": (10, 12), "armL": (2, 8), "armR": (12, 8)},  # 跨步最大
        {"legL": (8, 13), "legR": (7, 11), "armL": (11, 9), "armR": (3, 7)},   # 镜像：右前左后
        {"legL": (9, 13), "legR": (6, 12), "armL": (12, 8), "armR": (2, 8)},   # 过渡
        {"legL": (10, 12), "legR": (5, 12), "armL": (12, 8), "armR": (2, 8)},  # 跨步最大
    ]
    for spec in run_specs:
        p = base_parts(shift_y=0, body_x=-1)
        p["legL"] = spec["legL"]
        p["legR"] = spec["legR"]
        p["armL"] = spec["armL"]
        p["armR"] = spec["armR"]
        frames.append(compose_frame(pal, decor, p))

    # ---- 跳跃 10-11：腿收拢上抬 + 臂上举 ----
    p = base_parts(shift_y=-1, body_x=0)
    p["legL"] = (6, 10); p["legR"] = (9, 10); p["armL"] = (3, 6); p["armR"] = (12, 6)
    frames.append(compose_frame(pal, decor, p))
    p = base_parts(shift_y=-2, body_x=0)
    p["legL"] = (6, 9); p["legR"] = (9, 9); p["armL"] = (3, 5); p["armR"] = (12, 5)
    frames.append(compose_frame(pal, decor, p))

    # ---- 下落 12-13：腿伸展分开 + 臂上举 ----
    p = base_parts(shift_y=0, body_x=0)
    p["legL"] = (4, 12); p["legR"] = (10, 12); p["armL"] = (2, 6); p["armR"] = (13, 6)
    frames.append(compose_frame(pal, decor, p))
    p = base_parts(shift_y=1, body_x=0)
    p["legL"] = (3, 12); p["legR"] = (11, 12); p["armL"] = (2, 6); p["armR"] = (13, 6)
    frames.append(compose_frame(pal, decor, p))

    # ---- 攻击 14-17：右臂前伸 + 身体前倾（带冲击点）----
    p = base_parts(shift_y=0, body_x=0)
    p["armR"] = (11, 8)
    frames.append(compose_frame(pal, decor, p))
    p = base_parts(shift_y=0, body_x=-1)
    p["armR"] = (14, 8)
    c = [row[:] for row in compose_frame(pal, decor, p)]
    c[10][15] = hex_rgba(pal["accent"]); c[11][15] = hex_rgba(pal["accent"])   # 冲击点
    frames.append(c)
    p = base_parts(shift_y=0, body_x=-1)
    p["armR"] = (13, 8)
    c = [row[:] for row in compose_frame(pal, decor, p)]
    c[11][15] = hex_rgba(pal["accent"])
    frames.append(c)
    p = base_parts(shift_y=0, body_x=0)
    frames.append(compose_frame(pal, decor, p))

    return frames


def build_sheet(name):
    pal = PALETTES[name]
    decor = SKIN_DECOR[name]
    frames = frame_list(pal, decor)
    sheet = Image.new("RGBA", (512, 256), (0, 0, 0, 0))
    for i, canvas in enumerate(frames):
        frame_img = render_frame(canvas, scale=4)
        col = i % 8
        row = i // 8
        sheet.paste(frame_img, (col * 64, row * 64), frame_img)
    path = os.path.join(OUT_DIR, f"{name}.png")
    sheet.save(path, optimize=True)
    return path


if __name__ == "__main__":
    for skin in PALETTES:
        p = build_sheet(skin)
        img = Image.open(p)
        print(f"{skin}: {img.size} mode={img.mode}")
    print("ALL DONE")
