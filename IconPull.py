import ctypes
import random
import time
user32=ctypes.windll.user32
gdi32=ctypes.windll.gdi32
gdc=user32.GetDC(0)
icon1=user32.LoadIconW(0,32516)
icon2=user32.LoadIconW(0,32515)
icon3=user32.LoadIconW(0,32513)
groupicon=[icon1,icon2,icon3]
while True:
    user32.DrawIcon(gdc,int(random.randint(0,1920)),int(random.randint(0,1080)),random.choice(groupicon))
    gdi32.BitBlt(gdc,0,0,1920,1080,gdc,1,1,0x00CC0020)
    time.sleep(0.05)