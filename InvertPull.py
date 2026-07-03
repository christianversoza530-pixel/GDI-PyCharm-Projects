import ctypes
import time
user32 = ctypes.windll.user32
gdi32 = ctypes.windll.gdi32
gdc = user32.GetDC(0)
while True:
        gdi32.BitBlt(gdc,2,2,1920,1080,gdc,1,1,0x000660046)
        time.sleep(0.01)