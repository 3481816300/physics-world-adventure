# -*- coding: utf-8 -*-
"""
生成 6 个 Boss Sprite Sheet（512x128, 8列x2行, 每格64x64, 逻辑16x16, 透明背景, 硬边像素）。
帧映射：0-3 待机/攻击循环（2 姿态交替）、8-9 受击、10 击败、其余透明。
每个 Boss 独立剪影/体型/主色/动作方式。
"""
import os
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "assets", "sprites", "bosses")
os.makedirs(OUT_DIR, exist_ok=True)

CHAR_ROLE = {
    "A": "body", "a": "dark", "l": "light", "B": "body", "b": "dark",
    "E": "eye", "p": "pupil", "c": "accent", "f": "light", "P": "dark",
    "w": "white", "r": "red",
}

BOSSLIST = {
    # ---------- 岩石巨像：宽方石身、小眼、青色裂缝 ----------
    "stone-golem": {
        "pal": dict(body="#8b93a3", dark="#434a58", light="#c3cad6", eye="#ffd166", pupil="#2a2f3a", accent="#7fd8ff", white="#eef4ff", red="#ff6b57"),
        "A": [
            "....aaaaaaaa....",
            "..aAAAAAAAAAAa..",
            ".aAAAAAAAAAAAAa.",
            ".aAAAAAAEEAAAAa.",
            ".aAAAAApEEAAAAa.",
            ".aAAAAAAAAAAAAa.",
            ".aAAAAAAAAAAAAa.",
            ".aAAA.c.AAAcAAA.",
            "aAAAAAAAAAAAAAAa",
            "aAAcAAAAAAAcAAAa",
            "aAAAAAAAAAAAAAAa",
            "aAAaAAAAAAAAaAAa",
            ".aAAaaaaaaaAAa..",
            ".aPP..aaaa..PPa.",
            ".aPP..aaaa..PPa.",
            ".aPP........PPa.",
        ],
        "B": [
            "....aaaaaaaa....",
            "..aAAAAAAAAAAa..",
            ".aAAAAAAAAAAAAa.",
            ".aAAAAAAEEAAAAa.",
            ".aAAAAApEEAAAAa.",
            ".aAAAAAAAAAAAAa.",
            ".aAAAAAAAAAAAAa.",
            ".aAAA.c.AAAcAAA.",
            "aAAAAAAAAAAAAAAa",
            "aAAcAAAAAAAcAAAa",
            "aAAAAAAAAAAAAAAa",
            "aAAaAAAAAAAAaAAa",
            ".aAAaaaaaaaAAa..",
            ".aPPa..aaaa..aPP",
            ".aPPa..aaaa..aPP",
            ".aPP........aPP.",
        ],
    },
    # ---------- 风暴之眼：中央大眼、云环、闪电触须 ----------
    "storm-eye": {
        "pal": dict(body="#7b5cd6", dark="#3a2a6e", light="#a98df0", eye="#ffffff", pupil="#1a1040", accent="#ffe066", white="#ffffff", red="#ff6b57"),
        "A": [
            "....aaaaaaaa....",
            "...aAAAAAAa.....",
            "..aAAAAAAAAa....",
            ".aAAlAAAAAlAa...",
            ".aAAEEEEAAAAa...",
            ".aAEpppppEAAa...",
            ".aAEpppppEAAa...",
            ".aAAEEEEAAAAa...",
            "..aAAAAAAAAa....",
            "...aAAAAAAa.....",
            "....aaaaaaaa....",
            "..c......c......",
            ".c........c.....",
            "c..........c....",
            "............c...",
            "..............c.",
        ],
        "B": [
            "....aaaaaaaa....",
            "...aAAAAAAa.....",
            "..aAAAAAAAAa....",
            ".aAAlAAAAAlAa...",
            ".aAAEEEEAAAAa...",
            ".aAEpppppEAAa...",
            ".aAEpppppEAAa...",
            ".aAAEEEEAAAAa...",
            "..aAAAAAAAAa....",
            "...aAAAAAAa.....",
            "....aaaaaaaa....",
            "..c......c......",
            "..c......c......",
            "..c......c......",
            "..c......c......",
            "..c......c......",
        ],
    },
    # ---------- 余烬巨蛇：三角头、火冠、S 盘身 ----------
    "ember-serpent": {
        "pal": dict(body="#e2603a", dark="#7c2415", light="#ff9a66", eye="#fff4e2", pupil="#2b0d06", accent="#ffd166", white="#fff4e2", red="#ff6b57"),
        "A": [
            ".....cccc.......",
            "...cccAcc.......",
            "..cAAAAAACC.....",
            "..AAAAaAAEc.....",
            "..AAaAAAppc.....",
            "...AAaAAAA......",
            "..lAAaAAA.......",
            ".lAAAAaAAA......",
            "..lAAaAAA.......",
            "...AAaAAA.......",
            "....AAaAA.......",
            ".....AAaA.......",
            "......AAa.......",
            ".......AAa......",
            "........AA......",
            ".........AA.....",
        ],
        "B": [
            ".....cccc.......",
            "...cccAcc.......",
            "..cAAAAAACC.....",
            "..AAAAaAAEc.....",
            "..AAaAAAppc.....",
            "...AAaAAAA......",
            "....AAaAAA......",
            "..lAAaAAAA......",
            ".lAAAAaAAA......",
            "..lAAaAAA.......",
            "...AAaAA........",
            "....AAaA........",
            ".....AAa........",
            "......AAa.......",
            ".......AA.......",
            "........AA......",
        ],
    },
    # ---------- 潮汐甲虫：圆拱甲壳、水波纹、大钳 ----------
    "tidal-beetle": {
        "pal": dict(body="#2fa7c9", dark="#135c78", light="#7fe0ee", eye="#eafcff", pupil="#0a2233", accent="#b9f3ff", white="#eafcff", red="#ff6b57"),
        "A": [
            "..aaaaaaaa......",
            ".aaaaaaaaaa.....",
            ".aAllAAAAAAa....",
            ".aAAAAAAAAAAa...",
            ".aAAAAAAAAAAa...",
            ".cAACCCCAAc.....",
            ".aAAAAAAAAa.....",
            "..aAAAAAAa......",
            "..aAAaaAAa......",
            ".cAAa..aAAc.....",
            ".aAAa..aAAa.....",
            "..PP....PP......",
            "..PP....PP......",
            ".PP......PP.....",
            ".PP......PP.....",
            "................",
        ],
        "B": [
            "..aaaaaaaa......",
            ".aaaaaaaaaa.....",
            ".aAllAAAAAAa....",
            ".aAAAAAAAAAAa...",
            ".aAAAAAAAAAAa...",
            ".cAACCCCAAc.....",
            ".aAAAAAAAAa.....",
            "..aAAAAAAa......",
            "..aAAaaAAa......",
            ".cAAa..aAAc.....",
            "..cA....Ac......",
            "..PP....PP......",
            "..PP....PP......",
            ".PP......PP.....",
            ".PP......PP.....",
            "................",
        ],
    },
    # ---------- 齿轮骑士：齿轮头、肩甲、盾 ----------
    "gear-knight": {
        "pal": dict(body="#b9c2d4", dark="#5c6577", light="#e8edf7", eye="#ffd166", pupil="#23283a", accent="#ffd166", white="#e8edf7", red="#ff6b57"),
        "A": [
            "....cc..........",
            "...cAAc.........",
            "..cAAAAc........",
            "..cAAccAc.......",
            "..cAAccAc.......",
            "..cAAAAc........",
            "...cAAc.........",
            "..AAAAAAAA......",
            ".aAAAAAAAa......",
            ".aAAlAAaAA......",
            ".aAAlAAaAA......",
            ".aAAaaAAa.......",
            ".aAAaaAAa.......",
            ".aPPa.aPP.......",
            ".aPPa.aPP.......",
            "..aa...aa.......",
        ],
        "B": [
            "....cc..........",
            "...cAAc.........",
            "..cAAAAc........",
            "..cAAccAc.......",
            "..cAAccAc.......",
            "..cAAAAc........",
            "...cAAc.........",
            "..AAAAAAAA......",
            ".aAAAAAAAa......",
            ".aAAlAAaAA......",
            ".aAAlAAaAA......",
            ".aAAaaAAa.......",
            ".aAAaaAAa.......",
            ".aPPa..aPP......",
            ".aPPa..aPP......",
            "..aa...aa.......",
        ],
    },
    # ---------- 虚空守卫：高瘦斗篷、面具亮眼、飘带 ----------
    "void-warden": {
        "pal": dict(body="#6b5ce7", dark="#241b52", light="#9d8fff", eye="#b9a6ff", pupil="#0d0a26", accent="#9be7ff", white="#e8e6ff", red="#ff6b57"),
        "A": [
            "....aaaa........",
            "...aAAa.........",
            "..aAAAAa........",
            "..aAEEAa........",
            "..aAppAa........",
            "..aAAAAa........",
            ".aAAAAAAa.......",
            "aAAAAAAAAa......",
            "aAAaAAaAAa......",
            "aAAaAAaAAa......",
            "aAAaAAaAAa......",
            ".aAAaAAaAAa.....",
            "..aAAaAAa.......",
            "..aAAaAAa.......",
            "..aAA..aAA......",
            "..aa....aa......",
        ],
        "B": [
            "....aaaa........",
            "...aAAa.........",
            "..aAAAAa........",
            "..aAEEAa........",
            "..aAppAa........",
            "..aAAAAa........",
            ".aAAAAAAa.......",
            "aAAAAAAAAa......",
            "aAAaAAaAAa......",
            "aAAaAAaAAa......",
            "aAAaAAaAAa......",
            ".aAAaAAaAAa.....",
            "..aAAaAAa.......",
            "..aAAaAAa.......",
            "..aAAa..aAA.....",
            "..aa......aa....",
        ],
    },
}

HEX = {}


def hex_rgba(hexs):
    if hexs in HEX:
        return HEX[hexs]
    h = hexs.lstrip("#")
    c = (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 255)
    HEX[hexs] = c
    return c


def rows_to_canvas(rows, pal):
    canvas = [[None] * 16 for _ in range(16)]
    for y, row in enumerate(rows):
        assert len(row) == 16, f"row {y} len={len(row)}: {row}"
        for x, ch in enumerate(row):
            if ch == ".":
                continue
            if ch in CHAR_ROLE:
                canvas[y][x] = hex_rgba(pal[CHAR_ROLE[ch]])
    return canvas


def shift(canvas, dx, dy):
    out = [[None] * 16 for _ in range(16)]
    for y in range(16):
        for x in range(16):
            c = canvas[y][x]
            if c is None:
                continue
            nx, ny = x + dx, y + dy
            if 0 <= nx < 16 and 0 <= ny < 16:
                out[ny][nx] = c
    return out


def debris(canvas, pal, n=3):
    """在画布中下部加 accent 碎片。"""
    import random
    random.seed(7)
    for _ in range(n):
        x = random.randint(0, 15)
        y = random.randint(9, 15)
        canvas[y][x] = hex_rgba(pal["accent"])
    return canvas


def hit_canvas(canvas, pal):
    """受击：向右偏移 + 碎片 + 白闪边。"""
    c = shift(canvas, 1, 0)
    c = debris(c, pal, 4)
    return c


def defeat_canvas(canvas, pal):
    """击败：上下错位 + 碎片四散。"""
    c = [[None] * 16 for _ in range(16)]
    for y in range(16):
        for x in range(16):
            px = canvas[y][x]
            if px is None:
                continue
            nx = x + (1 if y < 8 else -1)
            ny = y + (1 if y < 8 else 1)
            if 0 <= nx < 16 and 0 <= ny < 16:
                c[ny][nx] = px
    c = debris(c, pal, 6)
    return c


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


def build_sheet(name):
    cfg = BOSSLIST[name]
    pal = cfg["pal"]
    canvasA = rows_to_canvas(cfg["A"], pal)
    canvasB = rows_to_canvas(cfg["B"], pal)
    frames = [canvasA, canvasB, canvasA, canvasB]          # 0-3 循环
    frames += [None] * 4                                    # 4-7 透明
    frames.append(hit_canvas(canvasA, pal))                 # 8 受击
    frames.append(hit_canvas(canvasB, pal))                 # 9 受击
    frames.append(defeat_canvas(canvasA, pal))              # 10 击败
    sheet = Image.new("RGBA", (512, 128), (0, 0, 0, 0))
    for i, canvas in enumerate(frames):
        if canvas is None:
            continue
        img = render_frame(canvas, scale=4)
        col = i % 8
        row = i // 8
        sheet.paste(img, (col * 64, row * 64), img)
    path = os.path.join(OUT_DIR, f"{name}.png")
    sheet.save(path, optimize=True)
    return path


if __name__ == "__main__":
    for name in BOSSLIST:
        p = build_sheet(name)
        img = Image.open(p)
        print(f"{name}: {img.size} mode={img.mode}")
    print("ALL DONE")
