"""README 맨 위 도트 애니메이션(demo.gif)을 그린다.

    pip install pillow
    npm pack galmuri && tar xzf galmuri-*.tgz     # 도트 한글 폰트 (OFL-1.1)
    python docs/assets/demo.py package/dist

어디서 본 듯한 화면에서 어색한 곳을 짚고, 전후를 나란히 놓고, 고른 것만 반영한다.
"""
import math
import sys
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H, SCALE, TICK = 320, 136, 5, 80  # 도트 크기, 확대 배율, 한 프레임(ms)

COLORS = {  # Sweetie 16
    "k": "1a1c2c", "u": "5d275d", "r": "b13e53", "o": "ef7d57", "y": "ffcd75", "l": "a7f070", "g": "38b764", "t": "257179",
    "n": "29366f", "b": "3b5dc9", "s": "41a6f6", "c": "73eff7", "w": "f4f4f4", "a": "94b0c2", "e": "566c86", "f": "333c57",
}
KEYS = "".join(COLORS)
CLEAR = 16
PALETTE = [int(COLORS[key][i:i + 2], 16) for key in KEYS for i in (0, 2, 4)] + [255, 0, 255]

SPRITES = {
    "flame": """
        ..........n...........
        .........nsn..........
        .........nssn.........
        ........nscsn...n.....
        ...n....nscsbn.nsn....
        ..nsn..nsccssbnnsn....
        ..nssn.nsccssbnsbn....
        ...nssnssccssbssbn....
        ...nsssscccsssssbn....
        ..nssscccccccssssbn...
        ..nssccccccccccssbn...
        .nssccwwwwwwwwccssbn..
        .nsccwwwwwwwwwwccsbn..
        nssccwwwwwwwwwwccssbn.
        nsccwwwwwwwwwwwwccsbn.
        nsccwwkkwwwwkkwwccsbn.
        nsccwwkkwwwwkkwwccsbn.
        nsccwwkkwwwwkkwwccsbn.
        nssccwwwwwwwwwwccssbn.
        .nsccwwwwkkwwwwccsbn..
        .nssccwwwwwwwwccssbn..
        ..nbssccccccccssbbn...
        ...nbbssssssssbbbn....
        .....nnnnnnnnnnn......
    """,
    "beret": """
        .......uu.........
        .......uu.........
        ...uuuuuuuuuu.....
        .uurrrrrrrrrruu...
        urroorrrrrrrrrru..
        urorrrrrrrrrrrrru.
        urrrrrrrrrrrrrrrru
        .uurrrrrrrrrrrruu.
        ...uuuuuuuuuuuu...
    """,
    "brush": """
        ....u....
        ...uru...
        ..uorru..
        ..uorru..
        .uorrrru.
        .uorrrru.
        .uorrrru.
        .uuuuuuu.
        .uawaeeu.
        .uawaeeu.
        .uuuuuuu.
        ..uyoou..
        ..uyoou..
        ..uyoou..
        ...uyu...
        ...uyu...
        ...uyu...
        ...uuu...
    """,
    "check": """
        ......ww
        .....www
        w...www.
        ww.www..
        .wwww...
        ..ww....
    """,
    "cursor": """
        kk..........
        kwk.........
        kwwk........
        kwwwk.......
        kwwwwk......
        kwwwwwk.....
        kwwwwwwk....
        kwwwwwwwk...
        kwwwwwkkkk..
        kwwkwwk.....
        kwk.kwwk....
        kk..kwwk....
        .....kk.....
    """,
    "bread": """
        ....uuuuuuuuuuuuuuuuu....
        ..uuooooooooooooooooouu..
        .uoooyyyyyyyyyyyyyyyooou.
        uoooyywwwwwwwwwwwwwyyooou
        uooyywwwwwwwwwwwwwwwyyoou
        uooywwwwwwwwwwwwwwwwwyoou
        uoooywwwwwwwwwwwwwwwyooru
        .uuoywwwwwwwwwwwwwwwyouu.
        ..uoywwwwwwwwwwwwwwwyou..
        ..uoywwwwwwwwwwwwwwwyou..
        ..uoywwwwwwwwwwwwwwwyou..
        ..uoywwwwwwwwwwwwwwwyou..
        ..uoywwwwwwwwwwwwwwwyou..
        ..uoyywwwwwwwwwwwwwyyou..
        ..uooyyyyyyyyyyyyyyyoou..
        ..uroooooooooooooooooru..
        ...uuuuuuuuuuuuuuuuuuu...
    """,
}
TO_GREEN = str.maketrans("nbsc", "tggl")


def index(key):
    return CLEAR if key == "." else KEYS.index(key)


@lru_cache(None)
def sprite(name):
    rows = [row.strip() for row in SPRITES[name].strip().splitlines()]
    if name == "flame":
        rows = [row.translate(TO_GREEN) for row in rows]
    image = Image.new("P", (max(map(len, rows)), len(rows)), CLEAR)
    image.putdata([index(key) for row in rows for key in row.ljust(image.width, ".")])
    return image


def paste(canvas, image, x, y):
    mask = image.point([0 if i == CLEAR else 255 for i in range(256)], "L").convert("1")
    canvas.paste(image, (round(x), round(y)), mask)


@lru_cache(None)
def turned(name, angle):
    """손잡이 끝을 축으로 돌린 그림과 축 위치. 8배로 키워 돌린 뒤 줄여 모서리가 덜 깨지게 한다."""
    image = sprite(name)
    reach = image.height + image.width
    big = Image.new("P", (reach * 16, reach * 16), CLEAR)
    big.paste(image.resize((image.width * 8, image.height * 8)), ((reach - image.width // 2) * 8, (reach - image.height + 1) * 8))
    return big.rotate(-angle, Image.NEAREST, fillcolor=CLEAR).resize((reach * 2, reach * 2), Image.NEAREST), reach


def stylist(canvas, x, y, tick, angle, face=1, blink=False):
    """베레모를 쓴 도깨비불. (x, y)는 바닥 가운데."""
    image = sprite("flame")
    left, top = round(x) - 11, round(y) - image.height
    for row in range(image.height):
        sway = round(math.sin(tick * 0.9 + row * 0.55) * max(0, 9 - row) / 4.5)
        paste(canvas, image.crop((0, row, image.width, row + 1)), left + sway, top + row)
    if blink:
        for eye in (6, 12):
            ImageDraw.Draw(canvas).rectangle((left + eye, top + 15, left + eye + 1, top + 16), fill=index("w"))
    paste(canvas, sprite("beret"), left + 1, top + 3)
    tool, pivot = turned("brush", angle)
    if face < 0:
        tool = tool.transpose(Image.FLIP_LEFT_RIGHT)
    hand = round(x) + 11 * face
    paste(canvas, tool, hand - pivot + (face < 0), y - 6 - pivot)
    ImageDraw.Draw(canvas).rectangle((hand - 1, round(y) - 8, hand + 1, round(y) - 6), fill=index("w"), outline=index("t"))


FONTS = {"body": ("Galmuri11", 12), "bold": ("Galmuri11-Bold", 12), "small": ("Galmuri9", 10), "tiny": ("Galmuri7", 8)}


@lru_cache(None)
def words(text, style, key, zoom=1, edge=None):
    name, size = FONTS[style]
    face = ImageFont.truetype(str(Path(sys.argv[1]) / f"{name}.ttf"), size)
    image = Image.new("P", (face.getbbox(text)[2] + 2, size + 3), CLEAR)
    draw = ImageDraw.Draw(image)
    draw.fontmode = "1"
    if edge:
        for dx in range(3):
            for dy in range(3):
                draw.text((dx, dy), text, font=face, fill=index(edge))
    draw.text((1, 1), text, font=face, fill=index(key))
    return image.resize((image.width * zoom, image.height * zoom), Image.NEAREST)


def box(canvas, x, y, width, height, fill, edge):
    """모서리 한 점을 깎은 상자."""
    draw = ImageDraw.Draw(canvas)
    draw.rectangle((x + 1, y, x + width - 2, y + height - 1), fill=index(edge))
    draw.rectangle((x, y + 1, x + width - 1, y + height - 2), fill=index(edge))
    draw.rectangle((x + 1, y + 1, x + width - 2, y + height - 2), fill=index(fill))


def ease(value):
    value = max(0.0, min(1.0, value))
    return value * value * (3 - 2 * value)


PAGE_W, PAGE_H = 138, 82


@lru_cache(None)
def before():
    """AI에게 맡기면 흔히 나오는 화면."""
    page = Image.new("P", (PAGE_W, PAGE_H), index("w"))
    draw = ImageDraw.Draw(page)
    for y in range(52):  # 보라에서 파랑으로, 점을 섞어 번지게
        for x in range(PAGE_W):
            mix = (x + y) / (PAGE_W + 52) * 3 + ((x % 2) * 2 + (y % 2) * 3) % 4 / 4 - 0.4
            draw.point((x, y), fill=index("unb"[max(0, min(2, int(mix)))]))
    title = words("최고의 빵을 경험하세요", "tiny", "w")
    paste(page, title, (PAGE_W - title.width) // 2, 10)
    for wide, y in ((70, 24), (52, 28)):
        draw.line(((PAGE_W - wide) // 2, y, (PAGE_W + wide) // 2, y), fill=index("a"))
    for x in (36, 72):
        box(page, x, 35, 30, 10, "s", "c")
        draw.line((x + 7, 39, x + 22, 39), fill=index("w"))
    for x in (6, 50, 94):
        box(page, x, 57, 38, 22, "w", "a")
        box(page, x + 15, 60, 8, 7, "u", "u")
        draw.line((x + 8, 70, x + 29, 70), fill=index("a"))
        draw.line((x + 11, 74, x + 26, 74), fill=index("a"))
    return page


@lru_cache(None)
def after():
    page = Image.new("P", (PAGE_W, PAGE_H), index("w"))
    draw = ImageDraw.Draw(page)
    paste(page, words("오늘 구운 식빵", "bold", "k"), 5, 6)
    paste(page, words("한 덩이 4,500원", "tiny", "e"), 6, 22)
    box(page, 6, 35, 46, 13, "r", "u")
    paste(page, words("예약하기", "tiny", "w"), 12, 36)
    draw.rectangle((92, 0, PAGE_W, 52), fill=index("y"))
    paste(page, sprite("bread"), 102, 18)
    draw.line((6, 56, PAGE_W - 7, 56), fill=index("k"))
    for n, (when, what) in enumerate((("7시", "식빵"), ("9시", "바게트"), ("11시", "크림빵"))):
        x = (6, 46, 92)[n]
        paste(page, words(when, "tiny", "r"), x, 58)
        paste(page, words(what, "tiny", "k"), x, 68)
    return page


def window(canvas, x, y, page, edge="e", title=None):
    box(canvas, x, y, PAGE_W + 2, PAGE_H + 11, "f", edge)
    draw = ImageDraw.Draw(canvas)
    for n, key in enumerate("ryg"):
        draw.rectangle((x + 4 + n * 5, y + 4, x + 6 + n * 5, y + 6), fill=index(key))
    if title:
        paste(canvas, words(title, "tiny", "a" if edge == "e" else "w"), x + PAGE_W // 2 - 7, y)
    canvas.paste(page, (x + 1, y + 10))


SPOTS = ((116, 15, "뻔한 문구"), (31, 40, "뭘 누르지?"), (116, 68, "똑같은 카드"))  # 화면 안의 위치와 이유
PARTS = ((0, 31), (31, 53), (53, PAGE_H))                                           # 붓질 한 번에 바뀌는 높이
FLAGS, SPLIT, SWEEP, PICK, MERGE, END = (14, 24, 34), 54, 68, 106, 126, 158
STROKE = 11  # 붓질 한 번에 걸리는 시간
MIDDLE, LEFT, RIGHT, TOP, FLOOR = 90, 12, 168, 12, 117


def swept(tick):
    """붓이 지나간 만큼만 새 화면으로 바꾼 그림."""
    page = before().copy()
    for n, (top, bottom) in enumerate(PARTS):
        done = max(0.0, min(1.0, (tick - SWEEP - n * STROKE) / (STROKE - 2)))
        edge = round(PAGE_W * done)
        area = (0, top, edge, bottom) if n % 2 == 0 else (PAGE_W - edge, top, PAGE_W, bottom)
        if edge:
            page.paste(after().crop(area), area[:2])
    return page


def flag(canvas, x, y, n):
    ImageDraw.Draw(canvas).ellipse((x - 5, y - 5, x + 5, y + 5), fill=index("r"), outline=index("w"))
    paste(canvas, words(str(n + 1), "tiny", "w"), x - 2, y - 6)


def where(tick):
    """붓을 든 도깨비불의 (x, 바닥 높이, 붓 각도, 보는 쪽)."""
    seats = ((258, 76), (50, 100), (258, 80))
    if tick < SPLIT:
        x, y = 30, FLOOR
        for at, seat in zip(FLAGS, seats):
            step = ease((tick - at + 8) / 7)
            x, y = x + (seat[0] - x) * step, y + (seat[1] - y) * step
            if at - 2 <= tick <= at + 3:
                return x, y, 62 if tick % 2 else 50, -1 if seat[0] > 160 else 1
        return x, y - abs(math.sin(tick * 0.35)) * 2, 25, 1 if tick < FLAGS[0] - 8 or FLAGS[0] + 3 < tick < FLAGS[2] - 5 else -1
    if tick < SWEEP:
        step = ease((tick - SPLIT) / (SWEEP - SPLIT))
        return 258 + (RIGHT - 258) * step, 80 + (50 - 80) * step, 25, 1
    if tick < SWEEP + 3 * STROKE:
        n, step = divmod(tick - SWEEP, STROKE)
        go = min(1.0, step / (STROKE - 2))
        x = RIGHT + PAGE_W * (go if n % 2 == 0 else 1 - go)
        turn = 1 if n % 2 == 0 else -1
        return x - 10 * turn, TOP + 9 + PARTS[n][1] + (2 if step % 2 else 0), 105, turn
    rest = SWEEP + 3 * STROKE
    step = ease((tick - rest) / 6)
    if tick < MERGE:
        return 296 + (160 - 296) * step, 102 + (FLOOR - 102) * step, 25, 1
    step = ease((tick - MERGE) / 8)
    return 160 + (50 - 160) * step, FLOOR - abs(math.sin((tick - MERGE) * 0.45)) * (9 if tick > MERGE + 8 else 14), 25, 1


STATUS = ((0, "", "a"), (FLAGS[0], "어색한 곳 1", "o"), (FLAGS[1], "어색한 곳 2", "o"), (FLAGS[2], "어색한 곳 3", "o"),
          (SPLIT, "전후 비교", "c"), (PICK + 10, "이후를 선택", "y"), (MERGE, "반영 완료", "l"))


def frame(tick):
    canvas = Image.new("P", (W, H), index("k"))
    canvas.putpalette(PALETTE)
    draw = ImageDraw.Draw(canvas)
    draw.rectangle((0, FLOOR, W, H), fill=index("f"))
    draw.line((0, FLOOR, W, FLOOR), fill=index("e"))
    paste(canvas, words(">", "body", "l"), 7, FLOOR + 2)
    paste(canvas, words("/zhuzh:redesign AI 티 안 나게 바꿔줘", "body", "w"), 17, FLOOR + 2)
    _, status, key = [row for row in STATUS if row[0] <= tick][-1]
    label = words(status, "body", key)
    paste(canvas, label, W - label.width - 6, FLOOR + 2)

    apart = ease((tick - SPLIT) / 9)
    picked = tick >= PICK + 10
    if tick < MERGE:
        left = MIDDLE + (LEFT - MIDDLE) * apart
        if apart > 0:
            window(canvas, round(MIDDLE + (RIGHT - MIDDLE) * apart), TOP, swept(tick), "l" if picked else "w", "이후")
        window(canvas, round(left), TOP, before(), title="이전" if apart else None)
        for n, (x, y, why) in enumerate(SPOTS):
            if tick >= FLAGS[n]:
                at = round(left) + 1 + x
                flag(canvas, at, TOP + 10 + y, n)
                if tick < SPLIT - 2:
                    text = words(why, "body", "w")
                    side = 236 if x > PAGE_W // 2 else 84 - text.width - 7
                    end = side if x > PAGE_W // 2 else side + text.width + 6
                    draw.line((at + (6 if x > PAGE_W // 2 else -6), TOP + 10 + y, end, TOP + 10 + y), fill=index("r"))
                    box(canvas, side, TOP + 1 + y, text.width + 7, 18, "r", "u")
                    paste(canvas, text, side + 4, TOP + 3 + y)
        if picked:
            box(canvas, RIGHT + PAGE_W - 12, TOP - 6, 17, 15, "g", "w")
            paste(canvas, sprite("check"), RIGHT + PAGE_W - 8, TOP - 2)
    else:
        step = ease((tick - MERGE) / 8)
        drop = round(130 * ease((tick - MERGE) / 6))
        if drop < 120:
            window(canvas, LEFT, TOP + drop, before(), title="이전")
            draw.rectangle((0, FLOOR, 154, H), fill=index("f"))
            draw.line((0, FLOOR, 154, FLOOR), fill=index("e"))
            paste(canvas, words(">", "body", "l"), 7, FLOOR + 2)
            paste(canvas, words("/zhuzh:redesign AI 티 안 나게 바꿔줘", "body", "w"), 17, FLOOR + 2)
        window(canvas, round(RIGHT + (MIDDLE - RIGHT) * step), TOP, after(), "l")
        for n in range(5):  # 반짝임
            x, y = ((82, 20), (238, 34), (76, 74), (246, 84), (234, 8))[n]
            size = (tick + n * 3) % 10
            if step == 1 and size < 4:
                size = min(size, 3 - size) + 1
                draw.line((x - size, y, x + size, y), fill=index("y"))
                draw.line((x, y - size, x, y + size), fill=index("y"))

    x, y, angle, face = where(tick)
    stylist(canvas, x, y, tick, angle, face, tick % 41 in (20, 21))
    for n in range(3):
        age = tick - SWEEP - n * STROKE
        if 1 <= age < STROKE - 1:
            shout = words(("쓱!", "싹!", "쓱!")[n], "bold", "l", 1, "t")
            paste(canvas, shout, x - 12, y - 42 - min(age, 3))
    if tick >= MERGE + 8:
        shout = words("쓱싹!", "bold", "l", 2, "t")
        paste(canvas, shout, 254, 52 - (0, 3, 5, 6)[min(3, tick - MERGE - 8)])
    if PICK <= tick < MERGE + 2:
        step = ease((tick - PICK) / 8)
        paste(canvas, sprite("cursor"), 300 + (232 - 300) * step, 124 + (62 - 124) * step - (2 if tick in (PICK + 9, PICK + 10) else 0))
    return canvas


def main():
    frames, durations = [], []
    for tick in range(END):
        image = frame(tick)
        if frames and image.tobytes() == frames[-1].tobytes():
            durations[-1] += TICK
        else:
            frames.append(image)
            durations.append(TICK)
    big = [image.resize((W * SCALE, H * SCALE), Image.NEAREST) for image in frames]
    out = Path(__file__).with_name("demo.gif")
    big[0].save(out, save_all=True, append_images=big[1:], duration=durations, loop=0, optimize=True, disposal=1)
    print(f"{out.name}: {len(big)}프레임, {sum(durations) / 1000:.1f}초, {out.stat().st_size / 1024:.0f}KB")


if __name__ == "__main__":
    main()
