"""Miniaturile ep. 012. python3 thumbnails/make_ep012.py -> thumbnails/ep012/*.jpg"""
import sys,os,cairo; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","graphics","motion")); sys.path.insert(0,'.')
from office import *
from office import K
def out(n,fn):
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080); c=cairo.Context(s); fn(c); s.write_to_png("/tmp/th.png"); d=os.path.abspath("../../thumbnails/ep012"); os.makedirs(d,exist_ok=True); os.system(f"ffmpeg -v error -y -i /tmp/th.png -vf scale=1280:720:flags=lanczos -q:v 2 {d}/{n}.jpg")
def words(c,s,x,y,size,col=WHITE,al="left"):
    c.select_font_face("Bebas Neue"); c.set_font_size(size); e_=c.text_extents(s); X=x if al=="left" else x-e_.width/2 if al=="center" else x-e_.width; c.move_to(X,y); c.text_path(s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_source_rgb(.03,.04,.08); c.set_line_width(size*.17); c.stroke_preserve(); c.set_source_rgb(*col); c.fill()
def night(c): grad(c,hexc("0B1230"),hexc("24346A"),0,H)
def A(c):      # ea, noaptea, luminată de aparat
    night(c); glowc(c,1430,520,1100,SUN,.62); person(c,"joan",600,2010,1.72,mood="sad",look=(.75,.15),t=.2); headset(c,"joan",600,2010,1.72); glowc(c,900,560,520,SUN,.22); sm(c,.2,1440,860,2.35,False,"smile"); words(c,"TEACH ME.",1380,1040,250,WHITE,"center")
def B(c):      # carnetul ascuns
    night(c); glowc(c,1300,560,1000,SUN,.55); person(c,"joan",660,2010,1.72,mood="worried",look=(.75,.1),t=.2,pose="hold"); headset(c,"joan",660,2010,1.72); sm(c,.2,1500,820,2.0,False,"flat"); y=2010+(-D["joan"]["h"]+135+350)*1.72; notebook(c,660,y+10,1.0,-.06); [circle(c,660+q*165,y+70,56,SKIN["joan"],INK,13) for q in(-1,1)]; words(c,"NOT THIS PART.",1330,1040,210,SUN,"center")
out("A_teach_me",A); out("B_not_this",B)
