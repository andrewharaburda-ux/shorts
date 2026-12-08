import sys, math, colorsys, random; sys.path.insert(0,"/home/user/youtube")
from shortlib import *
CX,CY,RC=540,1000,440
SCALE=[261.6,293.7,329.6,392.0,440.0,523.3,587.3,659.3,784.0,880.0,1046.5]
MELODY=[0,2,4,5,4,2,3,4,6,5,4,2,0,1,2,4,5,7,6,4,5,7,8,7]
def marimba(au,t0,f,v):
    n=int(0.6*SR); ts=np.arange(n)/SR
    au.add((np.sin(2*np.pi*f*ts)+0.35*np.sin(2*np.pi*f*4*ts)*np.exp(-ts*30))*np.exp(-ts*7)*v,t0)
def click(au,t0,f,v):
    n=int(0.05*SR); ts=np.arange(n)/SR
    au.add(np.sin(2*np.pi*f*ts)*np.exp(-ts*90)*v,t0)
def hue(h,s=0.75,v=1.0,a=255):
    r,g,b=colorsys.hsv_to_rgb(h%1,s,v); return (int(r*255),int(g*255),int(b*255),a)
def hook_text(c,t,l1,l2,until,y=330):
    a=fade(t,0.1,until,0.3,0.4)
    put(c,text_img(l1,FB,76,WHITE),W/2,y,1,a); put(c,text_img(l2,FB,96,GOLD),W/2,y+100,1,a)
