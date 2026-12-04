"""Optional print artwork compositor. Requires Pillow and the fonts described in docs/MAINTENANCE.md."""
import argparse
import json
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[1]
NAVY, INK, WHITE = '#152F55', '#121820', '#FAFAF9'
GRAY, STEEL = '#D5D8DD', '#8597AF'
FACES = {'display': 'impact.ttf', 'mono': 'consolab.ttf', 'han': 'msyhbd.ttc',
         'regular': 'msyh.ttc', 'serif': 'timesbd.ttf'}

class Press:
    def __init__(self, fonts):
        self.fonts = fonts

    def type(self, draw, xy, text, face, size, color=INK, max_width=None):
        while True:
            font = ImageFont.truetype(str(self.fonts / FACES[face]), size)
            if max_width is None or draw.textlength(text, font=font) <= max_width:
                break
            size -= 1
        draw.text(xy, text, fill=color, font=font, anchor='lt')

    def hero(self, profile, art, dark=False, compact=False):
        w, h = (800, 684) if compact else (1400, 504)
        paper = '#182332' if dark else WHITE
        ink = WHITE if dark else INK
        fg = WHITE if dark else NAVY
        im = Image.new('RGB', (w,h), paper)
        d = ImageDraw.Draw(im)
        def t(x, y, text, face, size, color=None, max_width=None):
            self.type(d,(x,y),text,face,size,color or ink,max_width)
        # Masthead band and a solid block mark aligned to the text column.
        d.rectangle((0,0,w,48), fill=INK)
        d.rectangle((20,13,28,34),fill=WHITE)
        d.rectangle((32,13,38,34),fill=GRAY)
        t(52,13,profile['imprint'], 'mono',23,WHITE)
        t(w-208,13,'EDITION   /   '+profile['issue'],'mono',21,WHITE)
        if compact:
            t(23,68,profile['brand'],'display',99,fg,345)
            t(394,78,profile['publication'],'han',48)
            t(396,142,profile['identity'],'regular',26)
            mount(im, art, (16,196,w-16,598), top=.03)
            d.rectangle((16,196,w-17,597),outline=ink,width=2)
            t(23,623,'工程与创作', 'han',36)
            t(322,638,'SYSTEMS   /   MOVING IMAGE', 'mono',24)
        else:
            mount(im, art, (607,61,w-13,h-16), top=.03)
            d.rectangle((607,61,w-14,h-17),outline=ink,width=2)
            t(31,78,profile['publication'], 'han',54)
            d.line((34,156,576,156), fill=ink,width=2)
            t(24,174,profile['brand'], 'display',208,fg,548)
            t(35,378,profile['identity'], 'han',32)
            d.line((34,427,576,427), fill=ink,width=2)
            t(35,451,'SYSTEMS   /   MOVING IMAGE', 'mono',23)
        d.rectangle((0,0,w-1,h-1),outline=ink,width=2)
        return im

    def project(self, key, title, category, visual, top=.5, background=None):
        w, h = 900, 410
        im = Image.new('RGB', (w, h), '#E7EBF0')
        bounds = (409,51,w-12,h-12)
        if background:
            size = (bounds[2] - bounds[0], bounds[3] - bounds[1])
            im.paste(ImageOps.pad(visual, size, color=background), bounds[:2])
        else:
            mount(im, visual, bounds, top=top)
        d=ImageDraw.Draw(im)
        d.rectangle((11,51,409,h-12),fill=WHITE)
        d.line((0,39,w-1,39),fill='#8796A9',width=2)
        for x in (18,38,58):
            d.ellipse((x,14,x+9,23),fill='#7D8DA3')
        self.type(d,(82,10),category,'mono',21,NAVY,520)
        title_lines = title.split('\n')
        first_line = 183 if len(title_lines) == 1 else 137
        for row, label in enumerate(title_lines):
            self.type(d,(32,first_line+88*row),label,'display' if label.isascii() else 'han',78,INK,343)
        d.rectangle((32,335,103,341),fill=NAVY)
        d.rectangle((11,51,w-12,h-12),outline='#99A5B2',width=2)
        d.rectangle((0,0,w-1,h-1),outline='#8796A9',width=2)
        save(im,ROOT/'assets/projects'/f'{key}.webp')

    def calculus(self):
        im=Image.new('RGB',(720,340),NAVY)
        d=ImageDraw.Draw(im)
        for x in range(0,721,32): d.line((x,0,x,340),fill='#284569')
        for y in range(0,341,32): d.line((0,y,720,y),fill='#284569')
        def f(x):
            u=(x-74)/570
            return 250-137*u+60*math.sin(u*math.pi*2-.3)
        for i in range(16):
            x=74+i*35
            y=f(x)
            d.rectangle((x,y,x+34,281),fill='#466184',outline='#AEBCCD',width=2)
            for yy in range(math.ceil(y)+12,280,10):
                d.line((x+1,yy,x+32,yy),fill='#577398')
        d.line((46,283,687,283),fill=WHITE,width=3)
        d.line((74,305,74,70),fill=WHITE,width=3)
        d.line([(x, f(x)) for x in range(50,679)],fill=WHITE,width=5)
        for x in [214,494]:
            y=f(x)
            d.ellipse((x-5,y-5,x+5,y+5),fill=WHITE)
        self.type(d,(29,33),'RIEMANN SUM','mono',21,WHITE)
        self.type(d,(573,299),'n = 16','mono',19,WHITE)
        return im

    def newspaper(self):
        im=Image.new('RGB',(720,340),GRAY)
        d=ImageDraw.Draw(im)
        for y in range(4,340,10):
            for x in range(4+y%3,720,10): d.point((x,y),fill=STEEL)
        sheet=Image.new('RGBA',(366,319),WHITE)
        s=ImageDraw.Draw(sheet)
        s.rectangle((0,0,365,318),outline=INK,width=4)
        s.line((18,22,348,22),fill=INK,width=4)
        self.type(s,(19,35),'The Daily','serif',66,NAVY)
        s.line((18,105,348,105),fill=INK,width=3)
        s.line((18,112,348,112),fill=INK,width=1)
        s.rectangle((18,127,199,248),fill=NAVY)
        for a in [7,25,43,54]:
            s.ellipse((109-a,139,109+a,237),outline=WHITE,width=2)
        for a in [4,14,30,49]:
            s.ellipse((55,188-a,163,188+a),outline=WHITE,width=2)
        for col,start,end,ys in [(0,215,349,128),(1,18,200,261)]:
            for i,y in enumerate(range(ys,302,10)):
                s.rectangle((start,y,end-(i%4)*7,y+2),fill=INK)
        for x,y,a in [(270,57,-9),(211,26,0),(160,5,9)]:
            copy=sheet.rotate(a,Image.Resampling.BICUBIC,expand=True)
            im.paste(copy,(x,y),copy)
        return im

    def extraction(self, enriched=False):
        paper, ink = (NAVY, WHITE) if enriched else (GRAY, NAVY)
        im = Image.new('RGB', (720,340), paper)
        d = ImageDraw.Draw(im)
        for y in range(15,340,13):
            for x in range(15,720,13):
                d.point((x,y),fill=STEEL)

        def connector(left, right, y):
            d.line((left,y,right,y),fill=ink,width=4)
            d.polygon([(right,y),(right-14,y-8),(right-14,y+8)],fill=ink)

        for x, caption, columns in [(42,'WORD',3),(500,'EXCEL',4)]:
            d.rectangle((x,75,x+175,265),fill=paper,outline=ink,width=4)
            self.type(d,(x+15,90),caption,'mono',30,ink)
            d.rectangle((x+14,137,x+160,247),outline=ink,width=3)
            for row in range(1,5):
                line_y = 137+row*22
                d.line((x+14,line_y,x+160,line_y),fill=ink,width=2)
            for col in range(1,columns):
                line_x = x+14+(146*col)//columns
                d.line((line_x,137,line_x,247),fill=ink,width=2)
        d.rectangle((277,133,440,207),fill=ink)
        self.type(d,(296,158),'MAP FIELDS','mono',23,paper)
        connector(217,277,171)
        connector(441,500,171)
        if enriched:
            d.rectangle((278,27,440,91),fill=WHITE)
            self.type(d,(301,46),'KNOWLEDGE','mono',23,NAVY)
            d.line((359,91,359,133),fill=ink,width=4)
            d.polygon([(359,133),(351,119),(367,119)],fill=ink)
            self.type(d,(301,251),'RULES + CONTEXT','mono',15,WHITE)
        else:
            self.type(d,(293,251),'PREPROCESS + FILL','mono',15,NAVY)
        return im

    def editorial_plate(self, topic, skill=False):
        paper, ink = (NAVY, WHITE) if skill else ('#DCE3EB', NAVY)
        im = Image.new('RGB', (720,340), paper)
        draw = ImageDraw.Draw(im)
        for y in range(16,340,12):
            for x in range(16,720,12):
                draw.point((x,y),fill=STEEL)
        if topic == 'mapping':
            for x, label in [(45,'SOURCE'),(451,'TARGET')]:
                draw.rectangle((x,54,x+225,280),fill=paper,outline=ink,width=3)
                self.type(draw,(x+18,72),label,'mono',24,ink)
                for y in (115,149,183,217,251):
                    draw.line((x+18,y,x+207,y),fill=ink,width=2)
                draw.line((x+91,115,x+91,251),fill=ink,width=2)
            for y1,y2 in [(130,198),(165,130),(199,165)]:
                draw.line((269,y1,451,y2),fill=ink,width=3)
                draw.ellipse((447,y2-4,455,y2+4),fill=ink)
            self.type(draw,(247,300),'KEY  /  UNIT  /  SOURCE', 'mono',22,ink)
            return im
        for index in range(3):
            x = 30 + index * 228
            draw.rectangle((x,56,x+201,220),fill=paper,outline=ink,width=3)
            draw.line((x+17,190,x+181,190),fill=ink,width=2)
            draw.line((x+22,190,x+22,90),fill=ink,width=2)
            bars = 2**(index+1)
            stride = 145 / bars
            for bar in range(bars):
                left = x+26+bar*stride
                top = 190-(bar/bars)**2*100
                draw.rectangle((left,top,left+stride-2,190),outline=ink,width=2)
            draw.line([(x+k,190-100*((k-26)/145)**2) for k in range(26,172)],
                      fill=ink,width=3)
        draw.line((51,269,667,269),fill=ink,width=2)
        for index,x in enumerate((51,284,512)):
            draw.ellipse((x-5,264,x+5,274),fill=ink)
            self.type(draw,(x,286),(('00:00','00:14','00:26') if skill else ('INTRO','EXAMPLE','REFINE'))[index],
                      'mono',23,ink)
        return im

def mount(im, art, box, top=.5):
    x,y,r,b=box
    cropped=ImageOps.fit(art,(r-x,b-y),method=Image.Resampling.LANCZOS,centering=(.5,top))
    im.paste(cropped,(x,y))

def save(im,path):
    im.save(path,format='WEBP',quality=85,method=6)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fonts',type=Path,default=Path('C:/Windows/Fonts'))
    args=parser.parse_args()
    press=Press(args.fonts)
    profile=json.loads((ROOT/'profile.json').read_text(encoding='utf-8'))
    with Image.open(ROOT/'design/gerke.webp') as art:
        editions = [('cover',False,False),('night',True,False),
                    ('compact',False,True),('compact-night',True,True)]
        for name,dark,compact in editions:
            save(press.hero(profile,art,dark,compact),ROOT/'assets/hero'/f'{name}.webp')
    press.project('knowmotion','KnowMotion','AI ANIMATION',press.calculus(),background=NAVY)
    with Image.open(ROOT/'design/forest.webp') as forest:
        press.project('woodland','林地\n守卫战','2D ROGUELITE',forest,top=.66)
    press.project('daily','每日\nAI 事件','NEWS ARCHIVE',press.newspaper())
    press.project('document-etl','文档抽取\n工作台','DOCUMENT ETL',press.extraction(enriched=True),background=NAVY)
    guide_paper = '#DCE3EB'
    press.project('mapping-notes','表格映射\n实战','KNOWLEDGE DOC',press.editorial_plate('mapping'),background=guide_paper)
    press.project('manim-notes','Manim\n微课分镜','KNOWLEDGE DOC',press.editorial_plate('storyboard'),background=guide_paper)
    press.project('mapping-skill','映射审查\nSkill','AGENT SKILL',press.editorial_plate('mapping',skill=True),background=NAVY)
    press.project('manim-skill','动画分镜\nSkill','AGENT SKILL',press.editorial_plate('storyboard',skill=True),background=NAVY)

if __name__=='__main__':
    main()

