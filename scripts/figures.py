"""Regenerate the README illustration with Pillow and Liberation Sans."""
import json
from collections import Counter
from itertools import pairwise
from math import cos, sin
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

data = json.loads(Path("docs/compact.json").read_text())
scale = 3
paper, ink, teal, red = "#faf9f5", "#122a40", "#006b78", "#cc4728"
image = Image.new("RGB", (1200*scale, 870*scale), paper)
draw = ImageDraw.Draw(image)


def text(x, y, value, size, color=ink, weight="Bold"):
    font = ImageFont.truetype(f"LiberationSans-{weight}.ttf", size*scale)
    draw.text((x*scale, y*scale), str(value), font=font, fill=color, anchor="mm")


def vertices(name, density=1):
    path = data[name]
    for a,b in pairwise(path+path[:1]):
        n = density * sum(abs(i-j) for i,j in zip(a,b))
        for step in range(n):
            point = tuple((i*(n-step)+j*step)/n for i,j in zip(a,b))
            yield tuple(map(int,point)) if density == 1 else point


def diagram(cx, name):
    # Orthographic projection. Sort samples by depth to show overpasses.
    az, el = 0.47, 0.34
    samples = []
    for key, color in [('fixed',red), (name,teal)]:
        for x,y,z in vertices(key, 80):
            x,y,z = x-4,y-2,z-0.6
            u = x*cos(az)+y*sin(az)
            v = x*sin(az)-y*cos(az)
            h = v*sin(el)-z*cos(el)
            depth = v*cos(el)+z*sin(el)
            samples.append((depth,cx+46*u,243+46*h,color))
    passes = [(d-0.55,x,y,11,paper) for d,x,y,c in samples]
    passes += [(d,x,y,7,c) for d,x,y,c in samples]
    for _,x,y,radius,fill in sorted(passes):
        draw.ellipse(tuple(scale*t for t in (x-radius,y-radius,x+radius,y+radius)),fill)


for cx,key,label in [(300,"linked","A   /   Linked"),(900,"split","B   /   Split")]:
    text(cx,39,label,29)
    diagram(cx,key)
text(446,478,"Fixed square",23,red)
text(754,478,"Moving ring",23,teal)
draw.line((50*scale,510*scale,1150*scale,510*scale),"#ccd5d8",2*scale)
text(600,546,"Counts shared by A and B",27)

for axis,cx in enumerate((183,565,992)):
    def counts(name):
        return Counter(p[:axis]+p[axis+1:] for key in ('fixed',name) for p in vertices(key))
    table = counts("linked")
    assert table == counts("split") and sum(table.values()) == 56
    a,b = "xyz".replace("xyz"[axis],"")
    text(cx,589,f"Along {'xyz'[axis]}   ·   ({a}, {b})",21)
    xs,ys = zip(*table)
    for i in range(min(xs),max(xs)+1):
        x = cx+32*(i-(min(xs)+max(xs))/2)
        text(x,844,i,16,weight="Regular")
        for j in range(min(ys),max(ys)+1):
            y = 814-32*(j-min(ys))
            if i==min(xs):
                text(x-32,y,j,16,weight="Regular")
            n = table[i,j]
            fill = ["#eaece9","#c5e5df","#84c7c0","#418d95","#206579",ink][min(n,5)]
            draw.rectangle(tuple(t*scale for t in (x-15,y-15,x+15,y+15)),fill)
            if n:
                text(x,y,n,19,ink if n<3 else "white")
image.resize((2400,1740),Image.Resampling.LANCZOS).save("docs/puzzle.png")
