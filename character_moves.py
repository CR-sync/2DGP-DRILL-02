from pico2d import *

import math
open_canvas()

grass=load_image('grass.png')
character=load_image('character.png')

x=400
y=90
flag=False
while(True):
    if not flag:
        if (395 < x < 404) and (85 < y < 94):
            flag = True
        clear_canvas_now()
        grass.draw_now(400, 30)
        if(x<750 and y==90):
            character.draw_now(x,y)
            x=x+2
            delay(0.01)
        elif(x>=750 and y<550):
            character.draw_now(x, y)
            y = y + 2
            delay(0.01)
        elif(y>=550 and x>50):
            character.draw_now(x, y)
            x = x - 2
            delay(0.01)
        elif(x<=50 and y>90):
            character.draw_now(x, y)
            y = y - 2
            delay(0.01)

    elif flag:
        for angle in range(0,360,5):
            clear_canvas_now()
            grass.draw_now(400, 30)
            x=400+300*math.cos(angle/360*2*math.pi)
            y=300-300*math.sin(angle/360*2*math.pi)
            character.draw_now(x,y)
            delay(0.01)
        x=404
        y=90
        flag = False
close_canvas()