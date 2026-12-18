from PIL import Image, ImageDraw, ImageFont
import math, os

W, H = 900, 360
BG=(10,16,30); CYAN=(45,212,191); BLUE=(76,145,255); PURPLE=(174,112,255)
WHITE=(232,241,255); MUTED=(130,151,180)
stages=[
("INITIALIZING","A simple learning system",0),
("NLP UNLOCKED","Understanding human language",1),
("LLM CORE ONLINE","Building language intelligence",2),
("RAG + FINE-TUNING","Learning, retrieving and adapting",3),
("AI AGENT EVOLVED","Reasoning - Tools - Autonomy",4)]
def font(n,b=False):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if b else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p,n) if os.path.exists(p) else ImageFont.load_default()
def center(d,y,t,f,c):
    b=d.textbbox((0,0),t,font=f); d.text(((W-(b[2]-b[0]))/2,y),t,font=f,fill=c)
def frame(si,fi):
    im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im)
    for x in range(20,W,40): d.line((x,0,x,H),fill=(17,27,45))
    for y in range(20,H,40): d.line((0,y,W,y),fill=(17,27,45))
    title,sub,level=stages[si]
    center(d,20,"AI AGENT EVOLUTION",font(17,1),CYAN)
    center(d,52,title,font(29,1),WHITE); center(d,91,sub,font(15),MUTED)
    items=[("NLP",CYAN,180,190),("LLM",BLUE,315,150),("RAG",PURPLE,585,150),("TOOLS",(255,190,85),720,190),("AGENT",CYAN,450,140)]
    for i,(lab,col,x,y) in enumerate(items):
        if i<=level:
            r=25+int(3*math.sin(fi*math.pi/4+i))
            d.ellipse((x-r,y-r,x+r,y+r),outline=col,width=3)
            d.ellipse((x-r+6,y-r+6,x+r-6,y+r-6),fill=(21,34,55),outline=col)
            b=d.textbbox((0,0),lab,font=font(11,1)); d.text((x-(b[2]-b[0])/2,y-7),lab,font=font(11,1),fill=WHITE)
            d.line((x,y+r,450,260),fill=tuple(int(v*.55) for v in col),width=2)
    cx,cy=450,int(238+3*math.sin(fi*math.pi/4)); glow=CYAN if level<4 else PURPLE
    d.line((cx,cy-75,cx,cy-94),fill=glow,width=4); d.ellipse((cx-7,cy-104,cx+7,cy-90),fill=glow)
    d.rounded_rectangle((cx-63,cy-78,cx+63,cy+8),radius=22,fill=(24,39,63),outline=glow,width=4)
    d.ellipse((cx-35,cy-51,cx-17,cy-33),fill=CYAN); d.ellipse((cx+17,cy-51,cx+35,cy-33),fill=CYAN)
    d.rounded_rectangle((cx-20,cy-13,cx+20,cy-7),radius=3,fill=WHITE)
    d.rounded_rectangle((cx-48,cy+15,cx+48,cy+83),radius=15,fill=(20,31,52),outline=glow,width=3)
    d.text((cx-18,cy+37),"AI",font=font(19,1),fill=WHITE)
    d.line((cx-48,cy+34,cx-78,cy+55),fill=glow,width=7); d.line((cx+48,cy+34,cx+78,cy+55),fill=glow,width=7)
    d.ellipse((cx-86,cy+47,cx-70,cy+63),fill=BLUE); d.ellipse((cx+70,cy+47,cx+86,cy+63),fill=BLUE)
    d.rounded_rectangle((190,329,710,341),radius=6,fill=(30,43,63))
    d.rounded_rectangle((190,329,190+int(520*(si+1)/5),341),radius=6,fill=CYAN)
    center(d,300,f"CAPABILITY LEVEL {si+1} / 5",font(12,1),MUTED)
    return im
frames=[]
for s in range(5):
    for f in range(8): frames.append(frame(s,f))
    for _ in range(3): frames.append(frame(s,7))
frames[0].save("ai-agent-evolution.gif",save_all=True,append_images=frames[1:],duration=110,loop=0,optimize=True)
print("Created ai-agent-evolution.gif")
