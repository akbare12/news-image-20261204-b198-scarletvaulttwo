#!/usr/bin/env python3
"""Scarlet Vault Two - Friday 4 December 2026 front page (build-time renderer)."""
import math, os, textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
CREAM = (248, 238, 218); PAPER = (255, 250, 238); INK = (34, 24, 22)
SCARLET = (138, 16, 34); DEEP = (92, 9, 18); GOLD = (234, 180, 78)
TEAL = (18, 92, 96); SLATE = (52, 58, 72); SAND = (238, 220, 188)
FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size): return ImageFont.truetype(FD + name, size)
SERIF = lambda s: F("DejaVuSerif-Bold.ttf", s)
BOLD = lambda s: F("DejaVuSans-Bold.ttf", s)
REG = lambda s: F("DejaVuSans.ttf", s)
MONO = lambda s: F("DejaVuSansMono-Bold.ttf", s)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img, "RGBA")

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def text(x, y, s, font, fill=INK, anchor="la", spacing=2):
    d.multiline_text((x, y), s, font=font, fill=fill, anchor=anchor, spacing=spacing)

def para(x, y, s, font, width, fill=INK, lh=None, maxlines=9):
    lh = lh or int(font.size * 1.18)
    for i, ln in enumerate(wrap(s, font, width)[:maxlines]):
        d.text((x, y + i * lh), ln, font=font, fill=fill)
    return y + min(len(wrap(s, font, width)), maxlines) * lh

def rrect(box, r, fill, outline=None, width=1):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)

def rivets(box, col=GOLD):
    x0, y0, x1, y1 = box
    for cx, cy in [(x0+7,y0+7),(x1-7,y0+7),(x0+7,y1-7),(x1-7,y1-7)]:
        d.ellipse([cx-3, cy-3, cx+3, cy+3], fill=col, outline=DEEP)

def badge(cx, cy, n, r=13, fill=SCARLET):
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=fill, outline=(255,255,255), width=2)
    d.text((cx, cy), str(n), font=BOLD(13 if n < 10 else 11), fill=(255,255,255), anchor="mm")

# ---- 13 main stories: n, tag, headline, deck, scene kind, accent
MAIN = [
 (1,"INDONESIA · PAPUA","62 dead in Papua + 2 in Kendari = 64",
  "Police said Friday: 69 injured, 11,111 displaced; Wamena 39 dead. Main unrest was 1-2 Dec, not Friday. Reuters/AP · OFFICIAL","mount",SCARLET),
 (2,"RUSSIA · NUCLEAR","5 workers die at Sarov nuclear-arms centre",
  "Thu-night 3 Dec blast disclosed Fri. Gunpowder charge exploded at conventional ammo site; fire out, radiation normal, no public threat. Reuters/AP","flame",(176,64,20)),
 (3,"UKRAINE · WAR","Ukraine says it hit Sverdlov explosives plant",
  "Overnight into Fri, Dzerzhinsk (Nizhny Novgorod); 53rd GRAU Arsenal also targeted; governor: 2 industrial sites damaged by drones. Reuters/Gen. Staff","factory",TEAL),
 (4,"GAZA · AID","Gaza camps called 'disaster zones'",
  "Winter committee Fri urged move to higher ground. 22,500 tents flooded/damaged = Thu figure; 5-year-old drowned Wed. Anadolu/ANTARA","tent",(146,104,44)),
 (5,"IRAN · HORMUZ — CLAIM","IRGC CLAIM: 3 tankers hit mines, burned",
  "Fri claim: 2 north of Khasab, 1 near Musandam. No names/casualties; NOT independently verified. Distinct from 1 & 3 Dec claims. AP/Arab News","tanker",(20,70,120)),
 (6,"RUSSIA · UK/FRANCE","Burnham-Macron transcript row deepens",
  "UK envoy Nigel Casey told Moscow Fri transcript is fake; France summoned senior Russian official in Paris. Call allegedly 16 Oct. Reuters/AP","phone",SLATE),
 (7,"UNITED STATES · JOBS","US payrolls fall 6,000 in November",
  "Released Fri vs Reuters forecast +90,000; jobless 4.1% to 4.0% as workforce shrank. October revised +144,000. Reuters/BLS · OFFICIAL","chart",(24,96,64)),
 (8,"INDIA · RATES","RBI hikes repo rate 50bp to 6.00%",
  "Fri, MPC 5-1, from 5.50%. Oct retail inflation 6.09%, above 6% cap; stance 'calibrated tightening'. RBI/Reuters · OFFICIAL","percent",(180,110,16)),
 (9,"MARKETS · CRYPTO","Bitcoin tests $50,000, near $51,100",
  "Fri snapshot, lowest since Aug 2024 (CoinDesk); US spot BTC ETFs lost $715.6m Thu. Fast-moving, not a close. CoinDesk/Reuters","coin",(196,132,20)),
 (10,"TECH · OPENAI","OpenAI revenue ~$50bn, flat 2 months",
  "WSJ Fri: year to Nov ~$50bn, ~20% below Q4 internal target; AI/chip shares pressured, Nvidia about -4% early. WSJ/Investopedia","chip",(70,60,140)),
 (11,"SOUTH KOREA · COURTS","Yoon sentence cut 30 to 23 years",
  "Seoul appeals court Fri, drone-to-North case tied to 2024 martial-law pretext; Kim Yong-hyun 23y, Yeo In-hyung 10y. Reuters/Yonhap","gavel",(90,90,90)),
 (12,"NORTH KOREA · SUBMARINE","N. Korea nuclear sub nears final build",
  "S. Korean military intel disclosed Fri: 8,700-ton boat exterior in final stage; reactor fitted? service date? unclear. Reuters/Yonhap","sub",(30,60,90)),
 (13,"SAUDI ARABIA · HOUTHI","Saudi intercepts Houthi cruise missile",
  "Fri, toward Riyadh region, 2nd straight night. Debris injuring 4 was Thu, not Fri. Al Jazeera/Gulf News-SPA · REPORTED","missile",(120,40,90)),
]

ALSO = [
 "OECD lifts world growth to 3.2% in 2026, 3.3% 2027-28, published Fri - OECD/Reuters",
 "EU duties: China tyres 23.89-24.01%, thermal paper 28.8-70.5%, 5 years - Reuters/MLex",
 "Mercosur leaders meet in Montevideo amid Milei-Lula tension - Reuters/CNA",
 "Abby Choi ex-husband + 2 ex-in-laws jailed for life in Hong Kong - AP/BBC",
 "Ethiopia parliament: amended constitution effective 8 Dec - Abay Times/Fana",
 "Paris: ~40 nations, France/UK lead on Russia 'shadow fleet' - Reuters/Le Monde",
 "Estonia: would close Baltic to Russia if EU/NATO attacked - RND/Deutsche Welle",
 "Kyiv day of mourning; sometimes 700MW of 1,600MW needed - Reuters/SRN",
 "4 Syrian officers' bodies reach Damascus; died Thu in Saudi - SANA/Middle East Eye",
 "Trump: Putin not expected at Florida G20 14-15 Dec - AP/New York Post",
 "Bolton sentencing Fri 09:30 EST; prosecutors seek 5y + $2.25m - Reuters/AP",
 "Japan weighs ~70tn yen ($439bn) 5-yr defence budget vs 43tn - Reuters",
 "France to back EU Tesla assisted-driving approval, vote 15 Dec - Reuters",
 "6 EU public banks plan at least 500m euro defence-infra funds - Reuters/Euronext",
 "Tesla sends assisted-driving upgrade to some China models - Reuters/CarNewsChina",
 "Kioxia files US listing draft; buyback up to 25%, 2.2tn yen - Reuters/Morningstar",
 "AirAsia carbon surcharge RM2-RM15 intl from 15 Jan - Reuters/AFP",
 "Sensex +429.57 (+0.52%) to 83,796.94; Nifty 25,698.90 - Hindu BL/TradeBrains",
 "STOXX 600 -0.25% to 654.91 at 08:00 GMT after 6 rises - Reuters/Sharecast",
 "Brent ~$93, gold ~$3,735/oz in Fri snapshot - Moneycontrol/Hindu BL",
 "Verstappen fastest Abu Dhabi FP1 1:26.381; Leclerc +0.254 - BBC/F1i",
 "Real Madrid extend captain Valverde to 30 Jun 2031 - Real Madrid/Reuters",
 "Andhra chase 204/5, beat Punjab 203/8, first SMAT final - IANS/UniqueScores",
 "KL Rahul replaces Iyer as India ODI vice-captain vs Sri Lanka - Reuters/ESPNcricinfo",
 "Amarinder Singh quits BJP, returns to Congress after 5 years - Hindu BL/Devdiscourse",
 "Esther Wanja Muthoni back in Kenya with baby; sentence quashed 28 Nov - People Daily",
 "M5.3 quake 12:47 UTC, 113km NW of Lata, Solomon Is, 10km deep - USGS",
 "Baroda beat Vidarbha by 7 wkts, 167/3 chasing 162; final Sun - Hollywoodbets",
]

def scene(box, kind, accent, seed):
    x0, y0, x1, y1 = box; w, h = x1-x0, y1-y0
    skies = [(250,214,170),(196,224,232),(240,200,190),(210,228,200),(226,214,240)]
    d.rectangle(box, fill=skies[seed % len(skies)])
    d.ellipse([x1-34, y0+6, x1-12, y0+28], fill=(248,196,80))          # sun
    d.rectangle([x0, y1-14, x1, y1], fill=(120,96,70))                  # ground
    cx, cy = (x0+x1)//2, (y0+y1)//2
    if kind == "mount":
        d.polygon([(x0+8,y1-14),(cx-18,y0+16),(cx+22,y1-14)], fill=(96,116,88))
        d.polygon([(cx-6,y1-14),(cx+34,y0+26),(x1-10,y1-14)], fill=(70,92,72))
        d.polygon([(cx-26,y0+30),(cx-18,y0+16),(cx-9,y0+30)], fill=(255,255,255))
        for i in range(5): d.rectangle([x0+14+i*16, y1-30, x0+24+i*16, y1-14], fill=accent)
    elif kind == "flame":
        d.rectangle([cx-42,y1-46,cx+42,y1-14], fill=(90,86,92))
        d.rectangle([cx+24,y0+14,cx+36,y1-40], fill=(70,66,74))
        for dx,hh in [(-26,44),(-6,58),(14,40)]:
            d.polygon([(cx+dx,y1-40),(cx+dx+10,y1-40-hh),(cx+dx+20,y1-40)], fill=(232,110,30))
            d.polygon([(cx+dx+5,y1-40),(cx+dx+10,y1-40-hh//2),(cx+dx+15,y1-40)], fill=(250,196,60))
    elif kind == "factory":
        d.rectangle([x0+12,y1-48,x1-14,y1-14], fill=(104,110,118))
        for i in range(3): d.rectangle([x0+22+i*30,y0+16,x0+32+i*30,y1-44], fill=(80,84,92))
        for i in range(4): d.ellipse([x0+18+i*30,y0+6,x0+38+i*30,y0+22], fill=(210,210,214))
        d.polygon([(x1-44,y0+8),(x1-16,y0+20),(x1-40,y0+26)], fill=accent)
    elif kind == "tent":
        for i,tx in enumerate([x0+16, cx-24, x1-62]):
            d.polygon([(tx,y1-14),(tx+24,y1-52),(tx+48,y1-14)], fill=[(214,196,160),(196,176,140),(224,206,172)][i])
            d.polygon([(tx+17,y1-14),(tx+24,y1-34),(tx+31,y1-14)], fill=(90,70,50))
        d.rectangle([x0,y1-20,x1,y1-14], fill=(90,140,170))
    elif kind == "tanker":
        d.rectangle([x0,y1-30,x1,y1-14], fill=(40,100,150))
        for i,tx in enumerate([x0+10, cx-30, x1-66]):
            d.polygon([(tx,y1-30),(tx+8,y1-20),(tx+52,y1-20),(tx+58,y1-30)], fill=(60,60,68))
            d.rectangle([tx+18,y1-44,tx+38,y1-30], fill=(150,60,50))
            d.polygon([(tx+24,y1-44),(tx+29,y1-62),(tx+34,y1-44)], fill=(240,120,40))
    elif kind == "phone":
        d.rounded_rectangle([cx-52,y0+12,cx-6,y1-16], 8, fill=(40,44,56))
        d.rounded_rectangle([cx+6,y0+12,cx+52,y1-16], 8, fill=(120,30,40))
        for i in range(3):
            d.line([cx-44,y0+28+i*14,cx-14,y0+28+i*14], fill=(240,240,240), width=3)
            d.line([cx+14,y0+28+i*14,cx+44,y0+28+i*14], fill=(255,220,180), width=3)
        d.line([cx-4,cy,cx+4,cy], fill=accent, width=4)
    elif kind == "chart":
        for i,hh in enumerate([46,38,30,18]):
            d.rectangle([x0+18+i*34,y1-14-hh,x0+42+i*34,y1-14], fill=accent if i<3 else SCARLET)
        d.line([x0+16,y0+22,x1-24,y1-40], fill=SCARLET, width=4)
        d.polygon([(x1-24,y1-40),(x1-40,y1-42),(x1-28,y1-54)], fill=SCARLET)
    elif kind == "percent":
        d.text((cx,cy-2), "%", font=SERIF(26 if h<60 else 56), fill=accent, anchor="mm")
        d.ellipse([cx-52,cy-min(34,h//2-2),cx+52,cy+min(34,h//2-2)], outline=accent, width=3)
        for i in range(6): d.rectangle([x0+12+i*24,y1-24,x0+24+i*24,y1-14], fill=(120,90,50))
    elif kind == "coin":
        rr = min(34, h//2-2)
        d.ellipse([cx-rr,cy-rr,cx+rr,cy+rr], fill=(246,190,70), outline=(170,120,30), width=3)
        d.text((cx,cy-1), "B", font=SERIF(24 if h<60 else 44), fill=(140,95,20), anchor="mm")
        d.line([x0+14,y0+18,cx-40,cy+16], fill=SCARLET, width=4)
        d.line([cx+40,cy+16,x1-16,y1-24], fill=SCARLET, width=4)
    elif kind == "chip":
        hh = min(30, h//2-4)
        d.rounded_rectangle([cx-36,cy-hh,cx+36,cy+hh], 6, fill=(44,48,72))
        d.rounded_rectangle([cx-20,cy-hh//2,cx+20,cy+hh//2], 4, fill=accent)
        for i in range(5):
            px = cx-28+i*14
            d.line([px,cy-hh,px,max(y0+2,cy-hh-6)], fill=(120,120,130), width=3)
            d.line([px,cy+hh,px,min(y1-2,cy+hh+6)], fill=(120,120,130), width=3)
    elif kind == "gavel":
        d.rectangle([cx-8,cy-34,cx+44,cy-14], fill=(120,80,44))
        d.line([cx+16,cy-14,cx-30,y1-22], fill=(100,66,36), width=9)
        d.rectangle([x0+16,y1-26,x1-16,y1-14], fill=(80,60,40))
        for i in range(4): d.rectangle([x0+20+i*30,y0+6,x0+30+i*30,max(y0+9,y1-28)], fill=(202,198,190))
    elif kind == "sub":
        d.rectangle([x0,y1-34,x1,y1-14], fill=(36,84,120))
        d.rounded_rectangle([x0+14,cy-8,x1-14,cy+18], 16, fill=(52,58,66))
        d.rectangle([cx-16,cy-30,cx+14,cy-8], fill=(52,58,66))
        d.line([cx,cy-30,cx,cy-44], fill=(52,58,66), width=4)
        for i in range(5): d.ellipse([x0+30+i*26,cy+1,x0+38+i*26,cy+9], fill=(250,220,140))
    elif kind == "missile":
        d.line([x0+16,y1-18,cx+10,cy-6], fill=(240,240,240), width=5)
        d.polygon([(cx+6,cy-16),(x1-22,y0+14),(cx+26,cy+6)], fill=(220,220,226), outline=accent)
        d.ellipse([cx-58,cy-2,cx-30,cy+26], fill=(240,150,60))
        d.polygon([(x1-52,y1-14),(x1-36,y1-52),(x1-20,y1-14)], fill=(150,140,120))
    d.rectangle(box, outline=(90,70,50), width=1)

# ---------- ticker strip (top) ----------
d.rectangle([0,0,W,28], fill=DEEP)
tick = "BTC ~$51,100 · BRENT ~$93 · GOLD ~$3,735 · SENSEX +0.52% · STOXX -0.25% · RBI 6.00% · PAYROLLS -6,000 · FP1 1:26.381"
d.text((512,14), tick, font=MONO(11), fill=(255,226,170), anchor="mm")

# ---------- masthead (left) ----------
d.rectangle([0,28,596,126], fill=(255,246,224))
d.rectangle([0,120,596,126], fill=SCARLET)
d.text((18,36), "THE WORLD IN ONE DAY", font=BOLD(13), fill=SCARLET)
d.text((16,54), "FRIDAY 4 DECEMBER 2026", font=SERIF(31), fill=DEEP)
d.text((18,100), "41 stories · 13 illustrated panels · date-checked, sources on every card", font=BOLD(12), fill=SCARLET)
d.ellipse([516,40,578,102], fill=DEEP, outline=GOLD, width=3)
for a in range(0,360,45):
    d.line([547+24*math.cos(math.radians(a)),71+24*math.sin(math.radians(a)),
            547+29*math.cos(math.radians(a)),71+29*math.sin(math.radians(a))], fill=GOLD, width=3)
d.text((547,71), "41", font=SERIF(24), fill=(255,248,232), anchor="mm")

# ---------- map (right) ----------
mx0,my0,mx1,my1 = 596,28,1024,300
d.rectangle([mx0,my0,mx1,my1], fill=(58,104,116))
d.text((mx0+12,my0+8), "WHERE IT HAPPENED — pins = story numbers", font=BOLD(12), fill=(255,240,210))
# stylised continents (lon/lat-ish blobs inside map box)
def blob(pts, fill=(232,206,156)):
    d.polygon([(mx0+18+px*3.92, my0+34+py*2.55) for px,py in pts], fill=fill, outline=(110,140,100))
blob([(2,18),(16,8),(30,12),(28,26),(20,34),(14,44),(8,36),(2,28)])            # N America
blob([(18,48),(28,46),(32,58),(26,76),(20,84),(17,64)])                        # S America
blob([(44,16),(56,10),(62,20),(56,30),(46,28)])                                # Europe
blob([(46,34),(60,32),(64,48),(56,68),(48,60),(44,46)])                        # Africa
blob([(62,12),(88,8),(98,20),(92,34),(80,40),(76,54),(68,42),(60,28)])        # Asia
blob([(84,62),(96,60),(98,72),(86,74)])                                        # Australia
PINS = {1:(90,58),2:(70,16),3:(64,20),4:(66,34),5:(70,38),6:(58,18),7:(18,24),
        8:(76,42),9:(24,34),10:(12,28),11:(90,30),12:(92,24),13:(68,42)}
for n,(px,py) in PINS.items():
    cx, cy = mx0+18+px*3.92, my0+34+py*2.55
    d.ellipse([cx-10,cy-10,cx+10,cy+10], fill=SCARLET, outline=(255,255,255), width=2)
    d.text((cx,cy), str(n), font=BOLD(10), fill=(255,255,255), anchor="mm")
d.text((mx1-10,my1-8), "1 Papua · 5 Hormuz CLAIM · 7 US jobs · 11-12 Koreas", font=BOLD(10), fill=(255,240,210), anchor="rs")

# ---------- hero vault cards 1-3 (left) ----------
y = 132
for n,tag,head,deck,kind,accent in MAIN[:3]:
    box = [8,y,588,y+108]
    rrect(box,10,PAPER,outline=accent,width=2); rivets(box)
    scene([16,y+8,172,y+100], kind, accent, n)
    badge(30,y+22,n)
    d.text((182,y+8), tag, font=BOLD(11), fill=accent)
    yy = para(182,y+24,head,BOLD(17),398,lh=20,maxlines=2)
    para(182,yy+2,deck,REG(11),398,lh=14,maxlines=3)
    y += 114

# ---------- DATE CHECK (under map) ----------
box = [604,306,1016,468]
rrect(box,10,(255,244,214),outline=DEEP,width=2); rivets(box,DEEP)
d.text((618,314), "DATE CHECK — NOT FRIDAY, EXCLUDED", font=BOLD(15), fill=DEEP)
dc = ("Thu 3 Dec: Gonzalez back in Venezuela · Carney 2030 emissions miss · Kyiv mall "
      "strike (4 dead) · Nepal 3,915 missing declared dead · WMO El Nino warning · Kim ends "
      "China visit · Jensen Huang Senate testimony · 1-tanker Hormuz claim · Houthi debris "
      "hurt 4 · 22,500 Gaza tents figure. Wed 2 Dec: Gaza child drowned. "
      "1-2 Dec: Papua unrest (announced Fri). Thu night: Sarov blast (disclosed Fri). "
      "Also Thu, excluded: UBS 3,302 billionaires report · Europa Clipper flyby · Le Pen on "
      "Ukraine aid · CARE office hit in Nyala · Bangladesh ambush. "
      "Fri = announcement/claim day where cards say so — no Thursday story is dressed as Friday.")
para(618,336,dc,REG(10),384,lh=13,maxlines=10)

# ---------- timeline (middle) ----------
d.rectangle([0,474,W,520], fill=GOLD)
d.text((14,488), "TIMELINE", font=BOLD(12), fill=DEEP)
d.line([110,507,990,507], fill=DEEP, width=3)
nodes = [(175,"1-2 DEC · Papua unrest"),(360,"THU NIGHT · Sarov blast"),(545,"THU · tents, ETF -$715.6m"),
         (730,"FRI · announcements + CLAIM"),(930,"FRI · jobs, RBI, sport")]
for cx,top in nodes:
    d.ellipse([cx-7,500,cx+7,514], fill=SCARLET, outline=(255,255,255), width=2)
    d.text((cx,482), top, font=BOLD(11), fill=DEEP, anchor="ma")

# ---------- vault cards 4-13 ----------
cw, ch, gx, gy = 198, 140, 6, 522
for i,(n,tag,head,deck,kind,accent) in enumerate(MAIN[3:]):
    col, row = i % 5, i // 5
    x0 = 8 + col*(cw+gx); y0 = gy + row*(ch+6)
    box = [x0,y0,x0+cw,y0+ch]
    rrect(box,9,PAPER,outline=accent,width=2); rivets(box)
    scene([x0+6,y0+6,x0+cw-6,y0+44], kind, accent, n)
    badge(x0+20,y0+20,n,r=12)
    d.text((x0+8,y0+47), tag, font=BOLD(9), fill=accent)
    yy = para(x0+8,y0+59,head,BOLD(12),cw-16,lh=14,maxlines=2)
    para(x0+8,yy+1,deck,REG(9),cw-16,lh=11,maxlines=4)

# ---------- ALSO 14-41 (bottom) ----------
d.rectangle([0,812,W,836], fill=SCARLET)
d.text((14,817), "ALSO ON FRIDAY — 28 MORE, NUMBERED 14-41", font=BOLD(14), fill=(255,248,232))
d.text((1010,817), "every line sourced", font=BOLD(11), fill=GOLD, anchor="ra")
d.rectangle([0,836,W,992], fill=DEEP)
for i,item in enumerate(ALSO):
    col, row = i % 4, i // 4
    x0 = 8 + col*254; y0 = 840 + row*21.4
    if row % 2 == 0: d.rectangle([x0-2,y0-1,x0+250,y0+20], fill=(122,26,40))
    badge(x0+10,y0+9,14+i,r=9,fill=TEAL if i%2 else (150,96,20))
    para(x0+23,y0,f"{item}",REG(8),226,fill=(255,242,220),lh=9.5,maxlines=2)

# ---------- footer ----------
d.rectangle([0,992,W,1024], fill=DEEP)
d.text((14,1000), "Sources on each card · CLAIM vs OFFICIAL labelled · Papua 62+2=64, 69 hurt, 11,111 displaced · Sarov was Thu night, disclosed Fri",
       font=BOLD(11), fill=(255,232,196))
d.text((1010,1000), "41/41", font=SERIF(15), fill=GOLD, anchor="ra")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print(out, os.path.getsize(out))
