# Author: Habib Hamam
"""Area-proportional diagram of the baseline model at ages 10 and 85 (750 acquaintances by age 80)."""
from pathlib import Path
from math import sqrt
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import reportlab
for name in ('Vera','VeraBd'):
    pdfmetrics.registerFont(TTFont(name,str(Path(reportlab.__file__).parent/'fonts'/(name+'.ttf'))))
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
out=Path(__file__).resolve().parent/'Figures'/'Lifetime_network.pdf'
out.parent.mkdir(exist_ok=True)
c=Canvas(str(out),pagesize=(660,378))
c.setTitle('Lifetime acquaintances at ages 10 and 85, baseline model')
ink='#163146'
sea='#B3E1DC'
rust='#D68155'
white='#FFFFFF'
def color(col): c.setFillColor(HexColor(col))
def dot(x,y,r,col):
    color(col); c.circle(x,y,r,fill=1,stroke=0)
def label(x,y,t,size=15,col=ink,bold=False):
    color(col); c.setFont('VeraBd' if bold else 'Vera',size); c.drawCentredString(x,y,t)
def path(col,start,*steps):
    p=c.beginPath();p.moveTo(*start)
    for a in steps:
        if len(a)==2:p.lineTo(*a)
        else:p.curveTo(*a)
    p.close();color(col);c.drawPath(p,fill=1,stroke=0)
def person(x,y,old):
    c.saveState(); c.translate(x,y)
    if not old:c.scale(.83,.83)
    path(ink,(-37,-31),(-36,-12,-23,-10,-11,-6),(-11,3),(11,3),(11,-6),(23,-10,36,-12,37,-31),(37,-34),(-37,-34))
    dot(0,15,21,ink)
    for sign in [-1,1]:dot(sign*20,13,3.5,ink)
    if old:
        path(white,(-20,19),(-23,47,23,47,20,19),(15,22),(12,29),(0,25,-8,27,-13,29),(-16,21))
        c.setStrokeColor(HexColor(white));c.setLineWidth(2)
        for sign in [-1,1]:c.roundRect(sign*9-6,10,12,9,3,stroke=1,fill=0)
        c.line(-3,16,3,16)
        path(white,(-11,-7),(0,-14),(11,-7),(0,-32))
        path(ink,(-4,-14),(4,-14),(2,-18),(4,-27),(0,-33),(-4,-27),(-2,-18))
    else:
        path(ink,(-21,16),(-27,34,-10,42,4,39),(15,43),(13,38),(24,36,24,23,20,16))
        path(sea,(-14,-7),(0,-16),(14,-7),(0,-22))
    c.restoreState()
for x,age,n,l in [(170,10,63,62),(490,85,767,357)]:
    label(x,351,('(a)   Age 10' if age==10 else '(b)   Age 85'),19,ink,True)
    label(x,329,f'{n} people known by this age',15)
    dot(x,197,120,rust);dot(x,197,120*sqrt(l/n),sea)
    person(x,198,age==85)
    label(x,51,f'{l} living ({l/n:.0%})',17,'#105E59',True)
    label(x,28,f'{n-l} deceased ({(n-l)/n:.0%})',17,'#974122',True)
c.showPage();c.save()
