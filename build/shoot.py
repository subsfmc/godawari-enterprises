"""Render an HTML page to PNG with WeasyPrint + pdftoppm.
usage: shoot.py page.html width out.png [screen_height] [scale]
Full page when screen_height is 0."""
import sys, subprocess, tempfile, os
from weasyprint import HTML, CSS

page, width, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
sh = int(sys.argv[4]) if len(sys.argv) > 4 else 0
scale = float(sys.argv[5]) if len(sys.argv) > 5 else 1.5


import re
def media_flat(width):
    css=open(os.path.join(os.path.dirname(page),'site.css')).read()
    out=[]
    for m in re.finditer(r'@media \(max-width:(\d+)px\)\{',css):
        if int(m.group(1))<width: continue
        i=m.end();d=1;j=i
        while d:
            if css[j]=='{':d+=1
            elif css[j]=='}':d-=1
            j+=1
        out.append(css[i:j-1])
    return "\n".join(out)
src=open(page).read()
inj="<style>"+media_flat(width)+"\n"+open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"shot.css")).read()+("\n.full-only{display:none!important}" if sh else "")+"</style></head>"
if len(sys.argv)>6:
    lg=sys.argv[6]
    src=src.replace('<html lang="en" data-lang="en">','<html lang="%s" data-lang="%s">'%(lg,lg)).replace('<label class="on"><input class="sr" type="radio" name="lang" value="en"','<label><input class="sr" type="radio" name="lang" value="en"').replace('<label lang="%s"><input'%lg,'<label class="on" lang="%s"><input'%lg)
src=re.sub(r'<button\b','<span',src).replace('</button>','</span>')
tmp_page=os.path.join(os.path.dirname(page),"_shot.html")
open(tmp_page,"w").write(src.replace("</head>",inj,1))

def render(h):
    css = CSS(string=f"@page{{size:{width}px {h}px;margin:0}}")
    return HTML(filename=tmp_page, media_type="screen").render(stylesheets=[css])

if sh:
    doc = render(sh)
    pages = [doc.pages[0]]
else:
    doc = render(30000)
    root = doc.pages[0]._page_box.children[0]
    h = int(root.margin_height()) + 2
    doc = render(h)
    if len(doc.pages) > 1:
        print("warn: pages", len(doc.pages))
tmp = tempfile.mkdtemp()
pdf = os.path.join(tmp, "p.pdf")
doc.copy([doc.pages[0]]).write_pdf(pdf)
dpi = 96 * scale
subprocess.run(["pdftoppm", "-png", "-singlefile", "-r", str(dpi), pdf, out[:-4]], check=True)
os.remove(tmp_page)
print(out, "ok")
