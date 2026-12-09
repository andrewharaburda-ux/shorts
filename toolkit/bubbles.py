"""The 6 Biggest Bubbles in History: narrated long-form, 16:9.
python3 bubbles.py --plan | --still t.. | --part i n | --audio | --mux n
"""
import sys, math, os, subprocess, random
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, "/home/user/youtube")
import shortlib as SL
from shortlib import text_img, FB, FS, clamp, eout, eback, Audio, SR, plan, mix

W, H, FPS = 1920, 1080, 30
SCR = "/tmp/claude-0/s/348676788378/scratchpad/bub/"
OUT = "/home/user/youtube/long/bubbles.mp4"
os.makedirs(SCR, exist_ok=True)
WHITE, GOLD, GRAY, RED, GREEN = (255, 255, 255), (250, 204, 21), (148, 163, 184), (239, 68, 68), (34, 197, 94)
DIM = (100, 112, 138)


def make_bg():
    g = Image.radial_gradient("L").resize((W, H))
    return Image.composite(Image.new("RGBA", (W, H), (8, 10, 22, 255)), Image.new("RGBA", (W, H), (24, 30, 58, 255)), g)
BG = make_bg()

# ---------------- script ----------------
SECTIONS = [
 dict(id="intro", beats=[
  ("i1", "In 1637, a single tulip bulb sold for about the price of a house."),
  ("i2", "In 1720, Isaac Newton, one of the smartest people who ever lived, lost a fortune on one stock."),
  ("i3", "And in 1989, Japan's stock market hit a peak that took thirty four years to get back to."),
  ("i4", "These are the six biggest bubbles in history. How they grew, how they popped, and the pattern they all share.")]),
 dict(id="tulip", n=1, name="TULIP MANIA", place="Dutch Republic", year="1637", unit="Bulb price index (approx.)", pre="", fmt="{:,.0f}",
  pts=[(1636.80, 100), (1636.88, 160), (1636.95, 300), (1637.02, 600), (1637.07, 1000), (1637.10, 1100), (1637.12, 350), (1637.16, 140), (1637.25, 80), (1637.40, 60)],
  ticks=[(1636.83, "Nov 1636"), (1637.0, "Jan 1637"), (1637.09, "Feb"), (1637.25, "Apr"), (1637.4, "May")],
  rise=("t2", "t4b"), fall=("t5", "t5"), drop="-90%", beats=[
  ("t1", "Number one. Tulip Mania. The Dutch Republic, 1637."),
  ("t2", "Tulips had arrived in Europe from the Ottoman Empire, and they quickly became a status symbol for the rich."),
  ("t3", "The rarest bulbs, with flame like streaks on their petals, were the most wanted. The famous Semper Aw-gus-tus was reportedly offered for ten thousand guilders. Enough to buy a grand house on an Amsterdam canal."),
  ("t4", "Soon people were trading contracts for bulbs that were still in the ground, buying them only to sell them on at a higher price."),
  ("t4b", "Much of the trading happened in the back rooms of taverns, and some bulbs reportedly changed hands several times in a single day."),
  ("t5", "Then, in February 1637, buyers simply stopped showing up at an auction in Haarlem. Within days, prices collapsed. Some bulbs lost over ninety percent of their value."),
  ("t6", "Historians now think the damage to the wider economy was smaller than the legend says. But Tulip Mania became the world's first famous bubble.")],
  cards={"t2": ("STATUS SYMBOL", "Rare tulips = wealth"), "t3": ("10,000", "guilders for one bulb"), "t4": ("FUTURES", "bulbs still in the ground"), "t4b": ("TAVERNS", "where the trading happened"),
         "t5": ("-90%", "in a matter of days", RED), "t6": ("THE FIRST", "famous bubble in history")}),
 dict(id="miss", n=2, name="THE MISSISSIPPI BUBBLE", place="France", year="1720", unit="Mississippi Company share (livres)", pre="", fmt="{:,.0f}",
  pts=[(1719.0, 500), (1719.35, 700), (1719.6, 2500), (1719.75, 5000), (1719.92, 10000), (1720.0, 9500), (1720.25, 8000), (1720.45, 6000), (1720.7, 3000), (1720.9, 1500), (1721.0, 600)],
  ticks=[(1719.0, "1719"), (1719.5, "mid 1719"), (1720.0, "1720"), (1720.5, "mid 1720"), (1721.0, "1721")],
  rise=("m3", "m4b"), fall=("m5", "m5"), drop="-95%", beats=[
  ("m1", "Number two. The Mississippi Bubble. France, 1720."),
  ("m2", "France was drowning in debt from years of war. A Scottish gambler and economist named John Law offered a solution: paper money, and a company with the rights to trade with French Louisiana."),
  ("m3", "Law promised riches from the Mississippi valley. Shares in his company rose from about five hundred leev-ruh to around ten thousand, in less than a year."),
  ("m4", "To keep the price rising, Law's bank printed more and more paper money, and people used it to buy even more shares."),
  ("m4b", "Paris went wild. The word millionaire is said to have first become popular during this boom."),
  ("m5", "But Louisiana had none of the riches people imagined. It was mostly swamp and wilderness. In 1720, investors rushed to swap their paper for gold, and the whole system fell apart."),
  ("m6", "Law fled France. And for decades afterwards, the French deeply distrusted paper money and banks.")],
  cards={"m2": ("JOHN LAW", "Scottish gambler & economist"), "m3": ("20x", "500 to 10,000 livres"), "m4": ("PRINTING", "more paper money"), "m4b": ("MILLIONAIRE", "a brand new word"),
         "m5": ("COLLAPSE", "paper money for gold", RED), "m6": ("FLED", "Law escaped France")}),
 dict(id="south", n=3, name="THE SOUTH SEA BUBBLE", place="England", year="1720", unit="South Sea Company share (£)", pre="£", fmt="{:,.0f}",
  pts=[(1720.0, 128), (1720.15, 175), (1720.25, 300), (1720.35, 500), (1720.42, 750), (1720.48, 1000), (1720.6, 900), (1720.68, 770), (1720.74, 400), (1720.8, 200), (1720.95, 150)],
  ticks=[(1720.0, "Jan 1720"), (1720.25, "Apr"), (1720.5, "Jul"), (1720.75, "Oct"), (1720.95, "Dec")],
  rise=("s3", "s4"), fall=("s5", "s5"), drop="-85%", beats=[
  ("s1", "Number three. The South Sea Bubble. England, that very same year."),
  ("s2", "The South Sea Company took over part of Britain's national debt, in exchange for the right to trade with South America. In reality, it made very little money from trade."),
  ("s3", "It didn't matter. In 1720 the share price exploded, from about one hundred and twenty eight pounds in January, to around one thousand pounds by the summer."),
  ("s3b", "Other companies rushed to sell shares too. One was famously said to be for carrying on an undertaking of great advantage, but nobody to know what it is."),
  ("s4", "Isaac Newton bought in early and sold for a nice profit. Then he watched the price keep on climbing, and bought back in, near the top."),
  ("s5", "By the end of the year, the shares had fallen back to around one hundred and fifty pounds. Newton is said to have lost around twenty thousand pounds. Millions in today's money."),
  ("s6", "He reportedly said: I can calculate the motions of the heavenly bodies, but not the madness of people.")],
  cards={"s2": ("NATIONAL DEBT", "swapped for trade rights"), "s3": ("£128 → £1,000", "in six months"), "s3b": ("???", "\u201cnobody to know what it is\u201d"), "s4": ("ISAAC NEWTON", "bought back in near the top"),
         "s5": ("-£20,000", "Newton's loss", RED), "s6": ("“THE MADNESS", "OF PEOPLE”")}),
 dict(id="crash", n=4, name="THE GREAT CRASH", place="United States", year="1929", unit="Dow Jones Industrial Average", pre="", fmt="{:,.0f}",
  pts=[(1927.0, 155), (1928.0, 200), (1928.9, 290), (1929.4, 330), (1929.67, 381), (1929.83, 230), (1929.95, 248), (1930.3, 294), (1930.9, 165), (1931.5, 150), (1931.95, 78), (1932.52, 41), (1933.5, 100)],
  ticks=[(1927.0, "1927"), (1928.0, "1928"), (1929.0, "1929"), (1930.0, "1930"), (1931.0, "1931"), (1932.0, "1932"), (1933.0, "1933")],
  rise=("w2", "w3b"), fall=("w4", "w5"), drop="-89%", beats=[
  ("w1", "Number four. The Great Crash. America, 1929."),
  ("w2", "The Roaring Twenties were a boom time. Cars, radios and electricity were changing everyday life, and everyone wanted a piece of the stock market."),
  ("w3", "Many people bought shares on margin, putting down as little as ten percent and borrowing the rest. The Dow Jones rose to a record three hundred and eighty one points in September 1929."),
  ("w3b", "Legend has it that even shoeshine boys were handing out stock tips, and that Joseph Kennedy decided it was time to sell."),
  ("w4", "Then came Black Thursday, and Black Tuesday, in October. Panic selling wiped out billions of dollars in days, and borrowed money turned losses into ruin."),
  ("w5", "And the fall didn't stop there. By the summer of 1932, the Dow had fallen eighty nine percent, to just forty one points."),
  ("w6", "It took until 1954, twenty five years, for the market to get back to its 1929 peak. And the crash helped trigger the Great Depression.")],
  cards={"w2": ("ROARING 20s", "cars, radios, electricity"), "w3": ("10% DOWN", "the rest borrowed"), "w3b": ("STOCK TIPS", "from shoeshine boys"), "w4": ("BLACK TUESDAY", "October 29, 1929", RED),
         "w5": ("381 → 41", "Dow Jones, 1929 to 1932", RED), "w6": ("25 YEARS", "to recover")}),
 dict(id="japan", n=5, name="JAPAN'S BUBBLE ECONOMY", place="Japan", year="1989", unit="Nikkei 225 index", pre="", fmt="{:,.0f}",
  pts=[(1985, 12500), (1986, 16000), (1987, 21500), (1988, 28000), (1989, 31000), (1989.99, 38916), (1990.75, 20000), (1992.6, 14300), (1996.5, 22000), (1998.8, 13000), (2000.3, 20800), (2003.3, 7600), (2007.5, 18200), (2009.2, 7055), (2013, 15000), (2018, 24000), (2021, 28800), (2024.15, 39100)],
  ticks=[(1985, "1985"), (1990, "1990"), (1995, "1995"), (2000, "2000"), (2005, "2005"), (2010, "2010"), (2015, "2015"), (2020, "2020"), (2024, "2024")],
  peak=5, stamp=(700, 330), rise=("j2", "j3b"), fall=("j4", "j6"), drop="-82%", beats=[
  ("j1", "Number five. Japan's bubble economy. 1989."),
  ("j2", "In the late eighties, Japan's economy looked unstoppable. Interest rates were low, banks lent freely, and stock and land prices soared."),
  ("j3", "At the peak, the land under the Imperial Palace in Tokyo was said to be worth more than all the real estate in California. On the last trading day of 1989, the Nikkei index closed at almost thirty nine thousand."),
  ("j3b", "Japanese companies bought famous trophies around the world, like New York's Rockefeller Center, and a Van Gogh painting for a record price."),
  ("j4", "Then the central bank raised interest rates to cool things down. The bubble burst. Stocks fell, land prices fell, and banks were left with mountains of bad loans."),
  ("j5", "By 2009, the Nikkei had fallen by around eighty percent. Japan's lost decades had begun."),
  ("j6", "The Nikkei didn't beat its 1989 record until February 2024. Thirty four years later.")],
  cards={"j2": ("EASY MONEY", "low rates, easy loans"), "j3": ("38,916", "Nikkei peak, Dec 29 1989"), "j3b": ("ROCKEFELLER", "Center, bought in 1989"), "j4": ("RATES UP", "the bubble bursts", RED),
         "j5": ("-82%", "by 2009", RED), "j6": ("34 YEARS", "to beat the record")}),
 dict(id="dotcom", n=6, name="THE DOT-COM BUBBLE", place="United States", year="2000", unit="Nasdaq Composite", pre="", fmt="{:,.0f}",
  pts=[(1995.0, 750), (1996, 1050), (1997, 1300), (1998, 1550), (1999, 2200), (1999.75, 2750), (2000.19, 5049), (2000.3, 3300), (2000.5, 4000), (2000.95, 2470), (2001.25, 1640), (2001.7, 1420), (2002.1, 2000), (2002.77, 1114), (2003.5, 1700)],
  ticks=[(1995, "1995"), (1996, "1996"), (1997, "1997"), (1998, "1998"), (1999, "1999"), (2000, "2000"), (2001, "2001"), (2002, "2002"), (2003, "2003")],
  rise=("d2", "d3b"), fall=("d4", "d5"), drop="-78%", beats=[
  ("d1", "Number six. The dot com bubble. 2000."),
  ("d2", "The internet was the exciting new thing, and investors were desperate not to miss out. Any company with dot com in its name could raise millions, even with no profits at all."),
  ("d3", "The tech heavy Nasdaq index rose more than five times in five years, peaking above five thousand in March 2000."),
  ("d3b", "In January 2000, more than a dozen dot com companies paid millions of dollars each for adverts during the Super Bowl."),
  ("d4", "Then reality hit. Companies ran out of cash. Pets dot com went public in February 2000, and shut down just nine months later."),
  ("d5", "By October 2002, the Nasdaq had lost seventy eight percent of its value. Trillions of dollars were gone."),
  ("d6", "It took fifteen years for the Nasdaq to get back to its old high. But some survivors, like Amazon, went on to become giants.")],
  cards={"d2": (".COM", "no profits? no problem"), "d3": ("5,049", "Nasdaq peak, March 2000"), "d3b": ("SUPER BOWL", "the dot-com ad bowl"), "d4": ("PETS.COM", "public to shut down in 9 months", RED),
         "d5": ("-78%", "by October 2002", RED), "d6": ("15 YEARS", "to get back")}),
 dict(id="pattern", beats=[
  ("p1", "Six bubbles, nearly four hundred years apart. And yet, they all follow the same four steps."),
  ("p2", "Step one: a new, exciting idea. Exotic flowers. The New World. The internet."),
  ("p3", "Step two: easy money. Paper money, borrowed money, low interest rates."),
  ("p4", "Step three: everyone piles in, because prices keep going up. And people start to say: this time is different."),
  ("p5", "Step four: something small sparks a panic, and everyone tries to sell at once.")]),
 dict(id="outro", beats=[
  ("o1", "So, is there a bubble today? Some people point at A.I. stocks, or crypto. Others say this time really is different."),
  ("o2", "Which is exactly what people said, every single time. Tell me what you think in the comments, and subscribe for more stories like this.")]),
]
BEATS = [(s["id"], k, txt) for s in SECTIONS for k, txt in s["beats"]]
SEC = {s["id"]: s for s in SECTIONS}
S, E, SE, VOICE, DUR = plan(BEATS, speed=0.95, lead=0.6, gap=0.35, scene_gap=1.2, tail=3.0)
SEC_START = {s["id"]: S[s["beats"][0][0]] for s in SECTIONS}
ORDER = [s["id"] for s in SECTIONS]


def sec_at(t):
    cur = ORDER[0]
    for sid in ORDER:
        if t >= SEC_START[sid] - 0.6: cur = sid
    return SEC[cur]


# ---------------- helpers ----------------
_tc = {}
def T(s, fp, size, col):
    k = (s, fp, size, col)
    if k not in _tc: _tc[k] = text_img(s, fp, size, col)
    return _tc[k]


def put(c, img, cx, cy, sc=1.0, a=1.0, anchor="c"):
    if a <= 0.01: return
    if sc != 1.0: img = img.resize((max(1, int(img.width * sc)), max(1, int(img.height * sc))), Image.LANCZOS)
    if a < 0.999:
        img = img.copy(); img.putalpha(img.getchannel("A").point(lambda v: int(v * a)))
    x = cx - img.width / 2 if anchor == "c" else cx
    c.alpha_composite(img, (int(x), int(cy - img.height / 2)))


def peak_idx(s):
    return s.get("peak", max(range(len(s["pts"])), key=lambda i: s["pts"][i][1]))


def interp(pts, u):
    """Point along the polyline at fractional index u."""
    i = int(min(len(pts) - 2, max(0, math.floor(u)))); f = u - i
    (x0, y0), (x1, y1) = pts[i], pts[i + 1]
    return x0 + (x1 - x0) * f, y0 + (y1 - y0) * f


def smooth_ease(x): return x * x * (3 - 2 * x)


def chart_progress(s, t):
    pts = s["pts"]; ip = peak_idx(s); n = len(pts) - 1
    r0, r1 = S[s["rise"][0]], E[s["rise"][1]]; f0, f1 = S[s["fall"][0]], E[s["fall"][1]]
    if t < r0: return 0.0, ip
    if t < r1: return ip * smooth_ease(clamp((t - r0) / (r1 - r0))), ip
    if t < f0: return float(ip), ip
    if t < f1: return ip + (n - ip) * eout(clamp((t - f0) / max(0.1, (f1 - f0) * 0.75))), ip
    return float(n), ip


# chart box
CX0, CY0, CX1, CY1 = 140, 230, 1230, 900


def draw_chart(c, s, t, alpha):
    pts = s["pts"]; xs = [p[0] for p in pts]; ymax = max(p[1] for p in pts) * 1.12
    def P(x, y): return CX0 + (x - xs[0]) / (xs[-1] - xs[0]) * (CX1 - CX0), CY1 - y / ymax * (CY1 - CY0)
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    A = lambda v: int(v * alpha)
    # grid
    for k in range(5):
        yv = ymax / 1.12 * k / 4; _, yy = P(xs[0], yv)
        d.line((CX0, yy, CX1, yy), fill=(60, 72, 104, A(120)), width=1)
        lab = T(s["pre"] + s["fmt"].format(yv), FS, 24, DIM); L.alpha_composite(lab, (int(CX0 - 16 - lab.width), int(yy - lab.height / 2)))
    for xv, lab in s["ticks"]:
        xx, _ = P(xv, 0); im = T(lab, FS, 24, DIM); L.alpha_composite(im, (int(xx - im.width / 2), CY1 + 14))
        d.line((xx, CY1, xx, CY1 + 8), fill=(60, 72, 104, A(200)), width=2)
    d.line((CX0, CY1, CX1, CY1), fill=(90, 102, 134, A(255)), width=2)
    un = T(s["unit"], FS, 26, GRAY); L.alpha_composite(un, (CX0, CY0 - 50))
    u, ip = chart_progress(s, t)
    if u > 0:
        P2 = [P(*p) for p in pts]
        # build drawn path up to u
        path = [P2[0]]
        steps = int(u * 24) + 2
        for k in range(1, steps + 1):
            path.append(interp(P2, u * k / steps))
        # area fill
        poly = path + [(path[-1][0], CY1), (path[0][0], CY1)]
        d.polygon(poly, fill=(34, 197, 94, A(40)) if u <= ip + 0.01 else (239, 68, 68, A(36)))
        # line: green up to the peak, red after
        up = [q for q in path if q[0] <= P2[ip][0] + 0.01]
        if len(up) > 1: d.line(up, fill=GREEN + (A(255),), width=6, joint="curve")
        if u > ip:
            dn = [P2[ip]] + [q for q in path if q[0] > P2[ip][0]]
            if len(dn) > 1: d.line(dn, fill=RED + (A(255),), width=6, joint="curve")
        hx, hy = path[-1]
        # current value tag
        cur = interp([(0, p[1]) for p in pts], u)[1]
        col = GREEN if u <= ip else RED
        d.ellipse((hx - 11, hy - 11, hx + 11, hy + 11), fill=col + (A(255),))
        d.ellipse((hx - 20, hy - 20, hx + 20, hy + 20), outline=col + (A(120),), width=3)
        tag = T(s["pre"] + s["fmt"].format(cur), FB, 36, WHITE)
        tx = hx + 22 if hx + 22 + tag.width < CX1 + 60 else hx - 22 - tag.width; ty = max(CY0, hy - 44)
        L.alpha_composite(tag, (int(tx), int(ty - tag.height / 2)))
        # peak marker once passed
        if u >= ip:
            px, py = P2[ip]; k = clamp((u - ip) * 3)
            d.ellipse((px - 9, py - 9, px + 9, py + 9), fill=GOLD + (A(255),))
            pk = T("PEAK " + s["pre"] + s["fmt"].format(pts[ip][1]), FB, 30, GOLD)
            L.alpha_composite(pk, (int(min(max(CX0, px - pk.width / 2), CX1 - pk.width)), int(py - 58)))
    c.alpha_composite(L if alpha >= 1 else L)
    # drop stamp after the fall finishes
    n = len(pts) - 1
    if u >= n - 0.001:
        k = clamp((t - E[s["fall"][1]] * 0 - (S[s["fall"][0]] + (E[s["fall"][1]] - S[s["fall"][0]]) * 0.75)) / 0.4)
        sx, sy = s.get("stamp", (CX1 - 230, CY0 + 120))
        put(c, T(s["drop"], FB, 120, RED), sx, sy, 0.6 + 0.4 * eback(k), alpha * k)


def draw_cards(c, s, t, alpha):
    keys = [k for k, _ in s["beats"] if k in s["cards"] and t >= S[k] + 0.2]
    keys = keys[-4:]
    for j, k in enumerate(keys):
        card = s["cards"][k]; big, small = card[0], card[1]; col = card[2] if len(card) > 2 else GOLD
        a = alpha * clamp((t - S[k] - 0.2) / 0.35); off = (1 - eout(clamp((t - S[k] - 0.2) / 0.4))) * 60
        y = 250 + j * 165
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        d.rounded_rectangle((1330 + off, y, 1830 + off, y + 140), 18, fill=(26, 34, 62, int(230 * a)), outline=col + (int(200 * a),), width=3)
        c.alpha_composite(L)
        bi = T(big, FB, 50 if len(big) < 14 else 40, col); si = T(small, FS, 28, GRAY)
        put(c, bi, 1360 + off, y + 48, 1, a, anchor="l"); put(c, si, 1360 + off, y + 102, 1, a, anchor="l")


def draw_header(c, s, t, alpha):
    lab = f"#{s['n']}  {s['name']}"
    put(c, T(lab, FB, 40, WHITE), 140, 90, 1, alpha, anchor="l")
    put(c, T(f"{s['place']} · {s['year']}", FS, 30, GOLD), 140, 140, 1, alpha, anchor="l")
    # progress dots
    for i in range(6):
        x = 1660 + i * 34; on = i + 1 <= s["n"]
        d = ImageDraw.Draw(c); d.ellipse((x - 9, 81, x + 9, 99), fill=(GOLD if i + 1 == s["n"] else (WHITE if on else (50, 60, 90))) + (int(255 * alpha),))


def mini_chart(c, s, x, y, w, h, a):
    pts = s["pts"]; xs = [p[0] for p in pts]; ym = max(p[1] for p in pts)
    P = [(x + (p[0] - xs[0]) / (xs[-1] - xs[0]) * w, y + h - p[1] / ym * h) for p in pts]
    ip = peak_idx(s)
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((x - 24, y - 70, x + w + 24, y + h + 24), 18, fill=(22, 30, 56, int(220 * a)))
    d.line(P[:ip + 1], fill=GREEN + (int(255 * a),), width=5); d.line(P[ip:], fill=RED + (int(255 * a),), width=5)
    c.alpha_composite(L)
    put(c, T(f"{s['name'].replace('THE ', '')}", FB, 26, WHITE), x + w / 2, y - 40, 1, a)


def big_lines(c, lines, t0, t, alpha):
    for i, (txt, size, col, y) in enumerate(lines):
        k = clamp((t - t0 - i * 0.35) / 0.35)
        put(c, T(txt, FB, size, col), W / 2, y, 0.85 + 0.15 * eback(k), alpha * k)


# ---------------- frame ----------------
def frame(t):
    c = BG.copy(); s = sec_at(t); sid = s["id"]
    t_end = SE[sid]
    sa = clamp((t - (SEC_START[sid] - 0.6)) / 0.5) * clamp((t_end + 0.5 - t) / 0.5)
    if sid == "intro":
        if t < E["i1"] + 0.2:
            big_lines(c, [("1 TULIP BULB", 110, WHITE, 420), ("=", 90, GRAY, 540), ("1 HOUSE", 130, GOLD, 670)], S["i1"], t, sa * clamp((E["i1"] + 0.2 - t) / 0.3))
            put(c, T("1637", FB, 48, GRAY), W / 2, 260, 1, sa * clamp((E["i1"] + 0.2 - t) / 0.3))
        elif t < E["i2"] + 0.2:
            a = clamp((E["i2"] + 0.2 - t) / 0.3)
            big_lines(c, [("ISAAC NEWTON", 120, WHITE, 460), ("LOST A FORTUNE", 120, RED, 600)], S["i2"], t, a)
            put(c, T("1720", FB, 48, GRAY), W / 2, 300, 1, a * clamp((t - S["i2"]) / 0.3))
        elif t < E["i3"] + 0.2:
            a = clamp((E["i3"] + 0.2 - t) / 0.3)
            big_lines(c, [("34 YEARS", 150, GOLD, 470), ("TO GET THE MONEY BACK", 76, WHITE, 620)], S["i3"], t, a)
            put(c, T("1989", FB, 48, GRAY), W / 2, 300, 1, a * clamp((t - S["i3"]) / 0.3))
        else:
            a = sa
            k = clamp((t - S["i4"]) / 0.5)
            put(c, T("THE 6 BIGGEST BUBBLES", FB, 92, WHITE), W / 2, 150, 0.85 + 0.15 * eback(k), a * k)
            put(c, T("IN HISTORY", FB, 92, GOLD), W / 2, 260, 0.85 + 0.15 * eback(clamp((t - S["i4"] - 0.3) / 0.5)), a * clamp((t - S["i4"] - 0.3) / 0.35))
            for i, sid2 in enumerate(["tulip", "miss", "south", "crash", "japan", "dotcom"]):
                col, row = i % 3, i // 3
                ai = a * clamp((t - S["i4"] - 0.9 - i * 0.3) / 0.35)
                if ai > 0: mini_chart(c, SEC[sid2], 210 + col * 540, 470 + row * 300, 420, 170, ai)
    elif sid in ("tulip", "miss", "south", "crash", "japan", "dotcom"):
        b1 = s["beats"][0][0]
        title_end = E[b1] + 0.3
        if t < title_end + 0.4:
            a = sa * clamp((title_end + 0.4 - t) / 0.4)
            k = clamp((t - S[b1] + 0.4) / 0.5)
            put(c, T(f"#{s['n']}", FB, 200, GOLD), W / 2, 360, 0.8 + 0.2 * eback(k), a * k)
            put(c, T(s["name"], FB, 96, WHITE), W / 2, 560, 0.85 + 0.15 * eback(clamp((t - S[b1] - 0.1) / 0.5)), a * clamp((t - S[b1] - 0.1) / 0.3))
            put(c, T(f"{s['place']} · {s['year']}", FS, 48, GRAY), W / 2, 670, 1, a * clamp((t - S[b1] - 0.4) / 0.3))
        if t >= title_end:
            a = sa * clamp((t - title_end) / 0.5)
            draw_header(c, s, t, a); draw_chart(c, s, t, a); draw_cards(c, s, t, a)
    elif sid == "pattern":
        a = sa
        put(c, T("EVERY BUBBLE, SAME 4 STEPS", FB, 70, WHITE), W / 2, 120, 1, a * clamp((t - S["p1"]) / 0.4))
        # classic bubble curve
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        def f(x):  # 0..1 -> height 0..1
            return 0.12 + 0.88 * math.exp(-((x - 0.62) / 0.13) ** 2) * (1 if x < 0.62 else 1) + 0.05 * math.sin(x * 20) * x
        X0, X1, Y0, Y1 = 260, 1660, 300, 840
        prog = clamp((t - S["p1"] - 0.5) / (E["p5"] - S["p1"] - 1.0))
        n = int(200 * prog)
        pts = [(X0 + (X1 - X0) * i / 200, Y1 - (Y1 - Y0) * f(i / 200)) for i in range(n + 1)]
        if len(pts) > 1:
            pk = 124
            d.line(pts[:pk + 1], fill=GREEN + (int(255 * a),), width=7)
            if len(pts) > pk + 1: d.line(pts[pk:], fill=RED + (int(255 * a),), width=7)
        d.line((X0, Y1, X1, Y1), fill=(90, 102, 134, int(255 * a)), width=2)
        c.alpha_composite(L)
        steps = [("p2", "1. A NEW IDEA", 0.18), ("p3", "2. EASY MONEY", 0.42), ("p4", "3. “THIS TIME IS DIFFERENT”", 0.58), ("p5", "4. PANIC", 0.74)]
        for key, lab, xf in steps:
            k = clamp((t - S[key]) / 0.4)
            if k <= 0: continue
            x = X0 + (X1 - X0) * xf; y = Y1 - (Y1 - Y0) * f(xf)
            dd = ImageDraw.Draw(c); dd.ellipse((x - 14, y - 14, x + 14, y + 14), fill=GOLD + (int(255 * a * k),))
            col = RED if key == "p5" else GOLD
            put(c, T(lab, FB, 40, col), min(max(x, 330), 1590), y - 60 if key != "p5" else y + 10, 0.8 + 0.2 * eback(k), a * k)
    elif sid == "outro":
        a = sa
        big_lines(c, [("IS THERE A BUBBLE", 110, WHITE, 380), ("TODAY?", 150, GOLD, 530)], S["o1"], t, a)
        k = clamp((t - S["o2"] - 1.5) / 0.4)
        put(c, T("Tell me in the comments", FS, 52, WHITE), W / 2, 720, 1, a * k)
        k2 = clamp((t - S["o2"] - 3.0) / 0.4)
        if k2 > 0: SL.pill(c, "SUBSCRIBE", W / 2, 860, RED, WHITE, a * k2, 46)
    return c.convert("RGB")


# ---------------- audio ----------------
def make_audio():
    au = Audio(DUR)
    ch = [[110, 164.8, 220, 261.6], [87.3, 130.8, 174.6, 220], [130.8, 196, 261.6, 329.6], [98, 146.8, 196, 246.9]]
    t = 0; i = 0
    while t < DUR:
        au.pad(ch[i % 4], t, min(DUR, t + 8.4), 0.05); t += 8; i += 1
    for s in SECTIONS:
        if SEC_START[s["id"]] > 1: au.whoosh(SEC_START[s["id"]] - 0.3, 0.22)
        if "cards" in s:
            au.impact(SEC_START[s["id"]] - 0.2, 0.25)
            for k in s["cards"]: au.tick(S[k] + 0.2, 0.12)
            au.impact(S[s["fall"][0]], 0.45)
    au.save(SCR + "music.wav")
    mix(au, VOICE, SCR + "bubbles.wav", duck=0.3, music_level=0.35)


def bitrate():
    return int((91e6 * 8 / DUR - 140e3) / 1000)


if __name__ == "__main__":
    if "--plan" in sys.argv:
        print("duration", round(DUR, 1), "s =", round(DUR / 60, 2), "min; video kbps", bitrate())
        for s in SECTIONS: print(f"{int(SEC_START[s['id']]//60)}:{int(SEC_START[s['id']]%60):02d}  {s['id']}")
    elif "--still" in sys.argv:
        for v in map(float, sys.argv[sys.argv.index("--still") + 1:]): frame(v).save(f"{SCR}still_{v}.png")
    elif "--part" in sys.argv:
        i, n = int(sys.argv[sys.argv.index("--part") + 1]), int(sys.argv[sys.argv.index("--part") + 2])
        nf = int(DUR * FPS); a, b = nf * i // n, nf * (i + 1) // n; br = bitrate()
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-b:v", f"{br}k", "-maxrate", f"{int(br*1.6)}k", "-bufsize", f"{br*3}k",
                              "-pix_fmt", "yuv420p", "-profile:v", "high", "-g", "60", SCR + f"part{i}.mp4"], stdin=subprocess.PIPE)
        for f in range(a, b): p.stdin.write(frame(f / FPS).tobytes())
        p.stdin.close(); p.wait(); print("part", i, "rc", p.returncode)
    elif "--audio" in sys.argv:
        make_audio(); print("audio ok")
    elif "--mux" in sys.argv:
        n = int(sys.argv[sys.argv.index("--mux") + 1])
        open(SCR + "parts.txt", "w").write("".join(f"file 'part{i}.mp4'\n" for i in range(n)))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", SCR + "parts.txt", "-i", SCR + "bubbles.wav",
                        "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-ac", "2",
                        "-shortest", "-movflags", "+faststart", OUT], check=True)
        print("muxed", OUT, os.path.getsize(OUT) // 1e6, "MB")
