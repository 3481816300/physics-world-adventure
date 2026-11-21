# -*- coding: utf-8 -*-
"""验证 Sprite Sheet：尺寸、RGBA、网格、帧内容（非空/应空）。"""
import os
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ERRORS = []


def cell_nonempty(img, x, y, w, h):
    """格子内是否有不透明像素（允许边缘 1px 内全空不算空帧）。"""
    px = img.load()
    for yy in range(y, y + h):
        for xx in range(x, x + w):
            if px[xx, yy][3] > 0:
                return True
    return False


def check_sheet(path, cols, rows, cell, expect_nonempty, expect_empty):
    img = Image.open(path)
    if img.size != (cols * cell, rows * cell):
        ERRORS.append(f"{path}: 尺寸 {img.size} != {cols * cell}x{rows * cell}")
    if img.mode != "RGBA":
        ERRORS.append(f"{path}: 模式 {img.mode} != RGBA")
    for idx in expect_nonempty:
        col, row = idx % cols, idx // cols
        if not cell_nonempty(img, col * cell, row * cell, cell, cell):
            ERRORS.append(f"{path}: 帧 {idx} 应为非空但为空")
    for idx in expect_empty:
        col, row = idx % cols, idx // cols
        if cell_nonempty(img, col * cell, row * cell, cell, cell):
            ERRORS.append(f"{path}: 帧 {idx} 应为透明但含像素")
    # 硬边检查：非透明像素不应有半透明（alpha 介于 1-254）
    px = img.load()
    for yy in range(img.size[1]):
        for xx in range(img.size[0]):
            a = px[xx, yy][3]
            if 0 < a < 255:
                ERRORS.append(f"{path}: 存在半透明像素 ({xx},{yy}) alpha={a}")
                break
    print(f"OK   {os.path.basename(path)} {img.size}")


CHAR_DIR = os.path.join(ROOT, "assets", "sprites", "characters")
BOSS_DIR = os.path.join(ROOT, "assets", "sprites", "bosses")
NEWTON = os.path.join(ROOT, "assets", "newton.png")

# 角色：帧 0-17 非空，18-31 空
for name in ["boluo", "stardust", "lava", "deep", "aurora", "dawn", "night", "meadow", "candy"]:
    p = os.path.join(CHAR_DIR, f"{name}.png")
    check_sheet(p, 8, 4, 64, list(range(18)), list(range(18, 32)))

# Boss：0-3、8-10 非空，4-7 空
for name in ["stone-golem", "storm-eye", "ember-serpent", "tidal-beetle", "gear-knight", "void-warden"]:
    p = os.path.join(BOSS_DIR, f"{name}.png")
    check_sheet(p, 8, 2, 64, [0, 1, 2, 3, 8, 9, 10], list(range(4, 8)))

# 牛顿：index 1-30 中的已用帧非空；10/16/22-26 空
USED = [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 17, 18, 19, 20, 21, 27, 28, 29, 30]
EMPTY = [10, 16, 22, 23, 24, 25, 26]
img = Image.open(NEWTON)
if img.size != (3072, 1248):
    ERRORS.append(f"{NEWTON}: 尺寸 {img.size} != 3072x1248")
if img.mode != "RGBA":
    ERRORS.append(f"{NEWTON}: 模式 {img.mode} != RGBA")
for idx in USED:
    col, row = (idx - 1) % 24, (idx - 1) // 24
    if not cell_nonempty(img, col * 128, row * 208, 128, 208):
        ERRORS.append(f"{NEWTON}: 帧 index {idx} 应为非空但为空")
for idx in EMPTY:
    col, row = (idx - 1) % 24, (idx - 1) // 24
    if cell_nonempty(img, col * 128, row * 208, 128, 208):
        ERRORS.append(f"{NEWTON}: 帧 index {idx} 应为透明但含像素")
px = img.load()
for yy in range(1248):
    for xx in range(3072):
        a = px[xx, yy][3]
        if 0 < a < 255:
            ERRORS.append(f"{NEWTON}: 半透明像素 ({xx},{yy}) alpha={a}")
            break
print(f"OK   newton.png {img.size}")

print()
if ERRORS:
    print("FAILURES:")
    for e in ERRORS:
        print(" -", e)
    raise SystemExit(1)
print("全部 Sprite Sheet 验证通过 ✔")
