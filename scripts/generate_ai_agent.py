from PIL import Image, ImageDraw, ImageFont
import math, os

W,H=1000,420
BG1=(8,14,28); BG2=(13,25,45)
CYAN=(55,224,196); BLUE=(91,158,255); PURPLE=(183,128,255)
GOLD=(255,190,92); WHITE=(238,245,255); MUTED=(145,164,192)

# Each stage unlocks only the capabilities named in its title.
STAGES=[
    ("BOOTING UP","Every intelligent system starts somewhere",[]),
    ("NLP UNLOCKED","Understanding language and meaning",["NLP"]),
    ("LLM CORE ONLINE","Learning patterns • Generating language",["NLP","LLM"]),
    ("RAG + FINE-TUNING","Connecting knowledge • Adapting models",["NLP","LLM","RAG","FINE-TUNING"]),
    ("AI AGENT EVOLVED","Reasoning • Tools • Autonomous workflows",["NLP","LLM","RAG","FINE-TUNING","TOOLS","AGENT"]),
]
NODES={
    "NLP":(205,225,CYAN),
    "LLM":(350,170,BLUE),
    "RAG":(650,170,PURPLE),
    "FINE-TUNING":(795,225,GOLD),
    "TOOLS":(350,295,GOLD),
    "AGENT":(650,295,CYAN),
}

def font(n,b=False):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if b else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p,n) if os.path.exists(p) else ImageFont.load_default()

def center(d,y,t,f,c):
    box=d.textbbox((0,0),t,font=f)
    d.text(((W-(box[2]-box[0]))/2,y),t,font=f,fill=c)

def background():
    im=Image.new("RGB",(W,H))
    px=im.load()
    for y in range(H):
        t=y/(H-1)
        col=tuple(int(BG1[i]*(1-t)+BG2[i]*t) for i in range(3))
        for x in range(W): px[x,y]=col
    return im

def node(d,label,x,y,col,tick):
    r=29+int(2*math.sin(tick))
    d.ellipse((x-r-6,y-r-6,x+r+6,y+r+6),fill=(20,37,61),outline=col,width=2)
    d.ellipse((x-r+5,y-r+5,x+r-5,y+r-5),fill=(12,24,43),outline=col,width=2)
    f=font(11 if len(label)>7 else 13,True)
    box=d.textbbox((0,0),label,font=f)
    d.text((x-(box[2]-box[0])/2,y-7),label,font=f,fill=WHITE)

def robot(d,level,tick):
    cx,cy=500,230+int(2*math.sin(tick))
    accent=CYAN if level<4 else PURPLE
    d.ellipse((cx-72,cy+108,cx+72,cy+124),fill=(7,13,25))
    d.line((cx,cy-95,cx,cy-116),fill=accent,width=5)
    d.ellipse((cx-8,cy-132,cx+8,cy-116),fill=accent)
    d.rounded_rectangle((cx-72,cy-91,cx+72,cy+4),radius=25,fill=(23,42,69),outline=accent,width=4)
    d.rounded_rectangle((cx-59,cy-78,cx+59,cy-10),radius=18,fill=(13,27,48),outline=(44,76,109),width=1)
    d.ellipse((cx-39,cy-59,cx-19,cy-39),fill=CYAN)
    d.ellipse((cx+19,cy-59,cx+39,cy-39),fill=CYAN)
    d.rounded_rectangle((cx-22,cy-20,cx+22,cy-14),radius=3,fill=WHITE)
    d.rounded_rectangle((cx-18,cy+5,cx+18,cy+22),radius=6,fill=(49,81,119))
    d.rounded_rectangle((cx-57,cy+23,cx+57,cy+111),radius=19,fill=(20,35,59),outline=accent,width=3)
    d.rounded_rectangle((cx-35,cy+42,cx+35,cy+91),radius=10,fill=(11,23,41),outline=(52,83,120),width=1)
    label="AGENT" if level==4 else ("LLM" if level>=2 else "AI")
    f=font(18,True); box=d.textbbox((0,0),label,font=f)
    d.text((cx-(box[2]-box[0])/2,cy+55),label,font=f,fill=WHITE)
    d.line((cx-55,cy+45,cx-91,cy+73),fill=accent,width=9)
    d.line((cx+55,cy+45,cx+91,cy+73),fill=accent,width=9)
    d.ellipse((cx-101,cy+63,cx-83,cy+81),fill=BLUE)
    d.ellipse((cx+83,cy+63,cx+101,cy+81),fill=BLUE)

def make_frame(si,fi):
    title,subtitle,unlocked=STAGES[si]
    im=background(); d=ImageDraw.Draw(im)
    for x in range(0,W,50): d.line((x,0,x,H),fill=(17,32,53))
    for y in range(0,H,50): d.line((0,y,W,y),fill=(17,32,53))
    center(d,18,"VIMALESWAR A.  /  AI LAB",font(13,True),CYAN)
    center(d,49,title,font(29,True),WHITE)
    center(d,91,subtitle,font(15),MUTED)

    # Only render nodes explicitly unlocked by the current stage.
    cx,cy=500,230
    for label in unlocked:
        x,y,col=NODES[label]
        d.line((x,y,cx,cy-15),fill=tuple(int(v*.48) for v in col),width=2)
    for idx,label in enumerate(unlocked):
        x,y,col=NODES[label]
        node(d,label,x,y,col,fi*.6+idx)

    robot(d,si,fi*.6)
    d.rounded_rectangle((205,378,795,399),radius=10,fill=(24,42,66),outline=(40,61,88),width=1)
    progress=int(582*(si+1)/5)
    d.rounded_rectangle((209,382,209+progress,395),radius=7,fill=CYAN)
    status=f"EVOLUTION STAGE  {si+1} / 5"
    f=font(11,True); box=d.textbbox((0,0),status,font=f)
    d.text(((W-(box[2]-box[0]))/2,354),status,font=f,fill=MUTED)
    d.line((28,28,62,28),fill=(42,76,110),width=2); d.line((28,28,28,62),fill=(42,76,110),width=2)
    d.line((W-28,28,W-62,28),fill=(42,76,110),width=2); d.line((W-28,28,W-28,62),fill=(42,76,110),width=2)
    return im

frames = []

for s in range(5):
    for f in range(8):
        frames.append(make_frame(s, f))

    for _ in range(5):
        frames.append(make_frame(s, 7))

frames[0].save(
    "ai-agent-evolution-v3.gif",
    save_all=True,
    append_images=frames[1:],
    duration=100,
    loop=0,
    optimize=True,
    disposal=2
)

print("Created corrected ai-agent-evolution-v3.gif")
