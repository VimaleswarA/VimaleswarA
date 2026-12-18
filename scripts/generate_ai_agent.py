from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, os

W, H = 1000, 420
BG_TOP = (8, 14, 28)
BG_BOTTOM = (13, 25, 45)
CYAN = (55, 224, 196)
BLUE = (91, 158, 255)
PURPLE = (183, 128, 255)
GOLD = (255, 190, 92)
WHITE = (238, 245, 255)
MUTED = (145, 164, 192)
PANEL = (17, 31, 53)

STAGES = [
    ("BOOTING UP", "Every intelligent system starts somewhere", 0),
    ("NLP UNLOCKED", "Understanding language and meaning", 1),
    ("LLM CORE ONLINE", "Learning patterns • Generating language", 2),
    ("RETRIEVAL + FINE-TUNING", "Connecting knowledge • Adapting models", 3),
    ("AI AGENT EVOLVED", "Reasoning • Tools • Autonomous workflows", 4),
]

def get_font(size, bold=False):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf",
    ]
    for path in paths:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

def text_center(draw, y, text, font, fill):
    box = draw.textbbox((0, 0), text, font=font)
    draw.text(((W - (box[2] - box[0])) / 2, y), text, font=font, fill=fill)

def gradient_background():
    im = Image.new("RGB", (W, H))
    pix = im.load()
    for y in range(H):
        t = y / max(1, H - 1)
        c = tuple(int(BG_TOP[i] * (1-t) + BG_BOTTOM[i] * t) for i in range(3))
        for x in range(W):
            pix[x, y] = c
    return im

def draw_node(draw, x, y, label, color, pulse):
    r = 31 + int(2 * math.sin(pulse))
    # soft halo
    draw.ellipse((x-r-7,y-r-7,x+r+7,y+r+7), fill=(20,37,61), outline=color, width=2)
    draw.ellipse((x-r+5,y-r+5,x+r-5,y+r-5), fill=(12,24,43), outline=color, width=2)
    f = get_font(13, True)
    b = draw.textbbox((0,0),label,font=f)
    draw.text((x-(b[2]-b[0])/2, y-8), label, font=f, fill=WHITE)

def draw_robot(draw, cx, cy, level, tick):
    accent = CYAN if level < 4 else PURPLE
    bob = int(2 * math.sin(tick))
    cy += bob
    # shadow
    draw.ellipse((cx-76, cy+105, cx+76, cy+122), fill=(7,13,25))
    # antenna
    draw.line((cx,cy-95,cx,cy-116),fill=accent,width=5)
    draw.ellipse((cx-8,cy-132,cx+8,cy-116),fill=accent)
    # head shell
    draw.rounded_rectangle((cx-72,cy-91,cx+72,cy+4),radius=25,fill=(23,42,69),outline=accent,width=4)
    # glass panel
    draw.rounded_rectangle((cx-59,cy-78,cx+59,cy-10),radius=18,fill=(13,27,48),outline=(44,76,109),width=1)
    # eyes
    eye_y=cy-49
    draw.ellipse((cx-39,eye_y-10,cx-19,eye_y+10),fill=CYAN)
    draw.ellipse((cx+19,eye_y-10,cx+39,eye_y+10),fill=CYAN)
    # smile
    draw.rounded_rectangle((cx-22,cy-20,cx+22,cy-14),radius=3,fill=WHITE)
    # neck + body
    draw.rounded_rectangle((cx-18,cy+5,cx+18,cy+22),radius=6,fill=(49,81,119))
    draw.rounded_rectangle((cx-57,cy+23,cx+57,cy+111),radius=19,fill=(20,35,59),outline=accent,width=3)
    # chest display
    draw.rounded_rectangle((cx-35,cy+42,cx+35,cy+91),radius=10,fill=(11,23,41),outline=(52,83,120),width=1)
    label = "AGI" if level == 4 else ("LLM" if level >= 2 else "AI")
    f=get_font(18,True); b=draw.textbbox((0,0),label,font=f)
    draw.text((cx-(b[2]-b[0])/2,cy+55),label,font=f,fill=WHITE)
    # arms with joints
    draw.line((cx-55,cy+45,cx-91,cy+73),fill=accent,width=9)
    draw.line((cx+55,cy+45,cx+91,cy+73),fill=accent,width=9)
    draw.ellipse((cx-101,cy+63,cx-83,cy+81),fill=BLUE)
    draw.ellipse((cx+83,cy+63,cx+101,cy+81),fill=BLUE)

def make_frame(stage, frame_no):
    title, subtitle, level = STAGES[stage]
    im=gradient_background()
    d=ImageDraw.Draw(im)
    # subtle technical grid
    for x in range(0,W,50):
        d.line((x,0,x,H),fill=(17,32,53),width=1)
    for y in range(0,H,50):
        d.line((0,y,W,y),fill=(17,32,53),width=1)
    # top header
    text_center(d,18,"VIMALESWAR A.  /  AI LAB",get_font(13,True),CYAN)
    text_center(d,49,title,get_font(30,True),WHITE)
    text_center(d,91,subtitle,get_font(15),MUTED)

    # central robot is lower, leaving labels clear
    cx,cy=500,242
    nodes=[
        ("NLP",CYAN,205,226),
        ("LLM",BLUE,350,174),
        ("RAG",PURPLE,650,174),
        ("TOOLS",GOLD,795,226),
        ("AGENT",CYAN,500,143),
    ]
    # draw links first, only unlocked abilities
    for i,(label,col,x,y) in enumerate(nodes):
        if i<=level:
            d.line((x,y+32,cx,cy-20),fill=tuple(int(v*.58) for v in col),width=2)
    # connection dots and nodes
    for i,(label,col,x,y) in enumerate(nodes):
        if i<=level:
            draw_node(d,x,y,label,col,frame_no*0.6+i)
    draw_robot(d,cx,cy,level,frame_no*0.6)

    # footer progress panel
    d.rounded_rectangle((205,378,795,399),radius=10,fill=(24,42,66),outline=(40,61,88),width=1)
    progress=int(586*(stage+1)/len(STAGES))
    d.rounded_rectangle((209,382,209+progress,395),radius=7,fill=CYAN)
    status=f"EVOLUTION STAGE  {stage+1} / 5"
    f=get_font(11,True); b=d.textbbox((0,0),status,font=f)
    d.text(((W-(b[2]-b[0]))/2,354),status,font=f,fill=MUTED)
    # small decorative corner marks
    d.line((28,28,62,28),fill=(42,76,110),width=2); d.line((28,28,28,62),fill=(42,76,110),width=2)
    d.line((W-28,28,W-62,28),fill=(42,76,110),width=2); d.line((W-28,28,W-28,62),fill=(42,76,110),width=2)
    return im

frames=[]
for stage in range(5):
    for f in range(8):
        frames.append(make_frame(stage,f))
    for _ in range(5):
        frames.append(make_frame(stage,7))
frames[0].save("ai-agent-evolution.gif",save_all=True,append_images=frames[1:],
               duration=100,loop=0,optimize=True,disposal=2)
print("Created ai-agent-evolution.gif")
