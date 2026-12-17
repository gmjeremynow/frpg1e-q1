"""Build data/scenes.json and maps/*.webp. Usage: python3 tools/build_scenes.py MAPDIR WALLDIR [--no-images]"""
import json, os, sys
import cv2
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from build import uid
MID = "frpg1e-q1"
mapdir, walldir = sys.argv[1], sys.argv[2]
images = "--no-images" not in sys.argv
K = 8000 / 1932
def web(lst): return [(lab, round(x * K), round(y * K), ref) for lab, x, y, ref in lst]
NOTES = "intro|The Spider Ship"
PINS = {
 "web1": web([("About", 420, 1840, "web1|About"),
   ("1", 1033, 1378, "web1|1"), ("2", 1520, 1045, "web1|2"), ("3", 733, 705, "web1|3"), ("4", 447, 225, "web1|4"),
   ("1", 1028, 1188, "web1|1"), ("2", 1390, 1285, "web1|2"), ("3", 500, 590, "web1|3"), ("4", 205, 205, "web1|4")]),
 "web2": web([("About", 420, 1840, "intro|Wandering Monsters"), ("A", 1895, 1240, "web2|A"),
   ("5", 1234, 1405, "web2|5"), ("6", 1343, 722, "web2|6"), ("7", 725, 1305, "web2|7"), ("8", 528, 660, "web2|8"),
   ("5", 1050, 1475, "web2|5"), ("6", 1535, 715, "web2|6"), ("7", 805, 1118, "web2|7"), ("8", 455, 420, "web2|8")]),
 "web3": web([("About", 420, 1840, "intro|Wandering Monsters"), ("B", 322, 385, "web3|B"),
   ("9", 330, 985, "web3|9"), ("10", 1491, 1590, "web3|10"), ("11", 946, 670, "web3|11"), ("12", 652, 90, "web3|12"),
   ("9", 365, 1090, "web3|9"), ("10", 1780, 1620, "web3|10"), ("11", 805, 688, "web3|11"), ("12", 858, 62, "web3|12")]),
 "web4": web([("About", 420, 1840, "web4|About"), ("C", 1000, 965, "web4|Arrival"),
   ("A", 1117, 1127, "web4|A"), ("B", 1484, 1206, "web4|B"), ("C", 1117, 1484, "web4|C"), ("D", 1030, 1162, "web4|D"),
   ("E", 832, 983, "web4|E"), ("F", 725, 805, "web4|F"), ("G", 580, 482, "web4|G"), ("H", 840, 470, "web4|H"), ("I", 877, 822, "web4|I")]),
 "shipab": [("1", 1750, 6450, "shipab|1"), ("2", 1750, 5950, "shipab|2"), ("3", 2400, 5950, "shipab|3"), ("4", 2350, 6450, "shipab|4"),
   ("5", 2350, 5500, "shipab|5"), ("6", 1250, 6250, "shipab|6"), ("7", 1200, 5550, "shipab|7"), ("8", 1750, 5350, "shipab|8"),
   ("9", 1750, 4100, "shipab|9"), ("10", 600, 4100, "shipab|10"), ("11", 350, 2900, "shipab|11"), ("12", 350, 1850, "shipab|12"),
   ("13", 1750, 2300, "shipab|13"), ("L", 1750, 2600, "shipab|13"), ("DMZ", 1750, 3450, "shipab|13"), ("14", 2015, 1150, "shipab|14"),
   ("15", 1100, 950, "shipab|15"), ("15A", 1000, 500, "shipab|15A"), ("16", 2600, 950, "shipab|16"), ("16A", 2500, 500, "shipab|16A"),
   ("17", 1750, 850, "shipab|17"), ("18", 2900, 4100, "shipab|18"),
   ("S", 3200, 1900, NOTES), ("S", 3200, 3000, NOTES), ("S", 1300, 4700, NOTES), ("S", 2400, 4700, NOTES)],
 "shipcd": [("20A", 290, 210, "shipcd|20A"), ("20", 300, 280, "shipcd|20"), ("S", 600, 200, NOTES), ("21", 870, 250, "shipcd|21"),
   ("19", 300, 400, "shipcd|19"), ("19A", 600, 400, "shipcd|19"), ("23", 100, 950, "shipcd|23"), ("S", 1000, 900, NOTES),
   ("22", 600, 850, "shipcd|22"), ("L", 600, 800, "shipcd|22"), ("DMZ", 600, 520, "shipcd|22"),
   ("24C", 150, 1480, "shipcd|24"), ("24B", 300, 1480, "shipcd|24"), ("24A", 300, 1620, "shipcd|24"), ("24D", 300, 1740, "shipcd|24"),
   ("25", 420, 1600, "shipcd|25"), ("S", 650, 1500, NOTES), ("S", 830, 1480, NOTES), ("26", 680, 1700, "shipcd|26"),
   ("27", 530, 1950, "shipcd|27"), ("S", 380, 2000, NOTES), ("S", 380, 2120, NOTES), ("28", 680, 2050, "shipcd|28"),
   ("29A", 520, 2330, "shipcd|29"), ("29B", 380, 2210, "shipcd|29"), ("29C", 700, 2230, "shipcd|29"),
   ("29D", 340, 2420, "shipcd|29"), ("29D", 700, 2420, "shipcd|29"), ("29D", 440, 2500, "shipcd|29"), ("29D", 600, 2500, "shipcd|29")],
 "shipe": [("32", 800, 600, "shipe|32"), ("L", 800, 700, "shipe|32"), ("A", 623, 820, "shipe|32"), ("A", 1037, 820, "shipe|32"),
   ("B", 825, 448, "shipe|32"), ("C", 700, 430, "shipe|32"), ("C", 950, 430, "shipe|32"),
   ("33", 800, 1080, "shipe|33"), ("34", 800, 1560, "shipe|34"), ("35", 450, 1000, "shipe|35"), ("36", 450, 1500, "shipe|36"),
   ("31", 1230, 1720, "shipe|31"), ("S", 1230, 1150, "shipe|S"), ("30", 800, 1950, "shipe|30")],
 "shipfg": [("38", 530, 215, "shipfg|38"), ("G", 140, 600, "shipfg|Engine"),
   ("B", 340, 480, "shipfg|Engine"), ("B", 760, 480, "shipfg|Engine"), ("B", 290, 700, "shipfg|Engine"), ("B", 810, 700, "shipfg|Engine"),
   ("B", 290, 900, "shipfg|Engine"), ("B", 810, 900, "shipfg|Engine"), ("T", 530, 560, "shipfg|Engine"), ("T", 530, 850, "shipfg|Engine"),
   ("C", 110, 800, "shipfg|Engine"), ("C", 1130, 800, "shipfg|Engine"), ("D", 300, 1240, "shipfg|Engine"), ("D", 860, 1240, "shipfg|Engine"),
   ("M", 530, 1230, "shipfg|Engine"), ("M", 530, 1400, "shipfg|Engine"), ("M", 270, 1600, "shipfg|Engine"), ("M", 830, 1600, "shipfg|Engine"), ("M", 530, 1720, "shipfg|Engine"),
   ("F", 140, 2050, "shipfg|Engine"), ("B", 530, 1990, "shipfg|Engine"), ("T", 530, 2200, "shipfg|Engine"), ("C", 330, 2050, "shipfg|Engine"), ("C", 760, 2050, "shipfg|Engine"),
   ("37", 820, 2240, "shipfg|37"), ("M", 530, 2430, "shipfg|Engine")],
}
LABEL = {"G": "Deck G", "F": "Deck F"}
GRID = {"web1": 65, "web2": 65, "web3": 65, "web4": 65, "shipab": 174, "shipcd": 61, "shipe": 83, "shipfg": 62}
SCENES = [  # key, name, folder
 ("web1", "Demonweb Level 1", "The Web"), ("web2", "Demonweb Level 2", "The Web"), ("web3", "Demonweb Level 3", "The Web"), ("web4", "Demonweb Level 4", "The Web"),
 ("shipab", "Spider Ship: Decks A and B", "Spider Ship"), ("shipcd", "Spider Ship: Decks C and D", "Spider Ship"),
 ("shipe", "Spider Ship: Deck E", "Spider Ship"), ("shipfg", "Spider Ship: Decks F and G", "Spider Ship"),
]
pages = json.load(open(f"{ROOT}/data/ids.json"))["pages"]
TH = {"light": None, "sight": None, "sound": None, "attenuation": False}
def W(**k): return {"light": 20, "move": 20, "sight": 20, "sound": 20, "dir": 0, "door": 0, "ds": 0, "threshold": dict(TH), **k}
KIND = {"door": dict(door=1), "secret": dict(door=2), "locked": dict(door=1, ds=2), "bars": dict(light=0, sight=0, sound=0)}
out, report = [], []
os.makedirs(f"{ROOT}/maps", exist_ok=True)
FULL = {"shipab": "/mnt/user-data/uploads/Downloads/Spider Ship_Deck A&B.jpg", "shipcd": "/mnt/user-data/uploads/Downloads/Spider Ship_Deck C&D.jpg", "shipe": "/mnt/user-data/uploads/Downloads/Spider Ship_Deck E.jpg",
        "shipfg": "/mnt/user-data/uploads/Downloads/Spider Ship_Deck F&G.jpg"}
FULLGRID = {"shipab": 300, "shipcd": 300, "shipe": 300, "shipfg": 300}
for key, name, folder in SCENES:
    im = cv2.imread(f"{mapdir}/{key}.jpg"); h0, w0 = im.shape[:2]
    sx = sy = 1.0
    if key in FULL and os.path.exists(FULL[key]):
        im = cv2.imread(FULL[key]); sx, sy = im.shape[1] / w0, im.shape[0] / h0
        GRID[key] = FULLGRID[key]
    H, Wd = im.shape[:2]
    if images and not os.path.exists(f"{ROOT}/maps/{key}.webp"): cv2.imwrite(f"{ROOT}/maps/{key}.webp", im, [cv2.IMWRITE_WEBP_QUALITY, 82])
    w = json.load(open(f"{walldir}/walls_{key}.json")); assert (w["w"], w["h"]) == (w0, h0), key
    S4 = lambda c: [round(c[0] * sx), round(c[1] * sy), round(c[2] * sx), round(c[3] * sy)]
    walls = [W(_id=uid("wall", key, str(i)), c=S4(s[:4])) for i, s in enumerate(w["walls"])]
    for i, d in enumerate(w["doors"]): walls.append(W(_id=uid("door", key, str(i)), c=S4(d["c"]), **KIND[d["kind"]]))
    notes = []
    for i, (label, x, y, ref) in enumerate(PINS[key]):
        jid, pid, title = pages[ref]
        text = LABEL.get(label) or (title if label == "About" else label)
        big = key.startswith("web") or key in FULL
        notes.append({"_id": uid("note", key, str(i), label), "entryId": jid, "pageId": pid, "x": round(x * sx), "y": round(y * sy), "text": text,
                      "fontSize": 96 if big else 32, "iconSize": 200 if big else 64, "texture": {"src": "icons/svg/book.svg", "tint": "#ffb000"}, "textAnchor": 1, "global": False})
    report.append(f"{key}: {len(w['walls'])} walls, {len(w['doors'])} doors, {len(notes)} pins, grid {GRID[key]}")
    lid = uid("level", key)
    out.append({"_id": uid("scene", key), "name": name, "folder": folder, "navigation": False, "navName": "",
                "width": Wd, "height": H, "padding": 0.1, "backgroundColor": "#000000",
                "levels": [{"_id": lid, "name": "Map", "sort": 0, "background": {"src": f"modules/{MID}/maps/{key}.webp"}}],
                "initialLevel": lid,
                "grid": {"type": 1, "size": GRID[key], "distance": 10, "units": "ft", "style": "solidLines", "thickness": 1, "color": "#000000", "alpha": 0.12},
                "tokenVision": True, "environment": {"globalLight": {"enabled": key.startswith("ship")}, "darknessLevel": 1 if key.startswith("web") else 0},
                "walls": walls, "notes": notes, "flags": {MID: {"source": "color maps supplied by Jeremy; walls traced"}}})
json.dump(out, open(f"{ROOT}/data/scenes.json", "w"), ensure_ascii=False)
print("\n".join(report))
