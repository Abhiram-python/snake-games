import pygame
import random
from time import sleep
from math import sqrt

win=pygame.display.set_mode((800,500))

run=True

food_random_rand=True

snake_start_pos=[400,250]
snake_end_pos=[400,250]
length_difference=15

turn_points=[]

snake_move_up=False
snake_move_down=False
snake_move_left=False
snake_move_right=False

def dis(x1,y1,x2,y2):
    return sqrt((x2-x1)*(x2-x1)+(y2-y1)*(y2-y1))

while run==True:

    win.fill((0,0,0))

    #food

    if food_random_rand==True:
        food_x=random.randint(10,790)
        food_y=random.randint(10,490)
        food_random_rand=False
    
    pygame.draw.circle(win,(255,0,0),(food_x,food_y),10)


#movement

    if snake_move_up==True:
        snake_start_pos[1]-=1
    elif snake_move_down==True:
        snake_start_pos[1]+=1
    elif snake_move_left==True:
        snake_start_pos[0]-=1
    elif snake_move_right==True:
        snake_start_pos[0]+=1

    if len(turn_points)==0:
        if snake_move_up==True:
            snake_end_pos[1]=snake_start_pos[1]+length_difference
            snake_end_pos[0]=snake_start_pos[0]
        elif snake_move_down==True:
            snake_end_pos[1]=snake_start_pos[1]-length_difference
            snake_end_pos[0]=snake_start_pos[0]
        elif snake_move_left==True:
            snake_end_pos[0]=snake_start_pos[0]+length_difference
            snake_end_pos[1]=snake_start_pos[1]
        elif snake_move_right==True:
            snake_end_pos[0]=snake_start_pos[0]-length_difference
            snake_end_pos[1]=snake_start_pos[1]
        pygame.draw.line(win,(0,0,255),snake_start_pos,snake_end_pos,15)
        
    else:
        for i in range(len(turn_points)):
            if i==0:
                pygame.draw.line(win,(0,0,255),snake_end_pos,turn_points[i],15)
            else:
                pygame.draw.line(win,(0,0,255),turn_points[i-1],turn_points[i],15)
        pygame.draw.line(win,(0,0,255),turn_points[len(turn_points)-1],snake_start_pos,15)

        if turn_points[0][0]==snake_end_pos[0]:
            if turn_points[0][1]<snake_end_pos[1]:
                snake_end_pos[1]-=1
            elif turn_points[0][1]>snake_end_pos[1]:
                snake_end_pos[1]+=1
                
        if turn_points[0][1]==snake_end_pos[1]:
            if turn_points[0][0]>snake_end_pos[0]:
                snake_end_pos[0]+=1
            elif turn_points[0][0]<snake_end_pos[0]:
                snake_end_pos[0]-=1

        if snake_end_pos[0]==turn_points[0][0] and snake_end_pos[1]==turn_points[0][1]:
            turn_points.pop(0)

    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_UP:
                snake_move_up=True
                snake_move_down=False
                snake_move_left=False
                snake_move_right=False
                if length_difference!=15:
                    t_x=snake_start_pos[0]
                    t_y=snake_start_pos[1]
                    turn_points.append((t_x,t_y))

            if event.key==pygame.K_DOWN:
                snake_move_up=False
                snake_move_down=True
                snake_move_left=False
                snake_move_right=False
                if length_difference!=15:
                    t_x=snake_start_pos[0]
                    t_y=snake_start_pos[1]
                    turn_points.append((t_x,t_y))


            if event.key==pygame.K_LEFT:
                snake_move_up=False
                snake_move_down=False
                snake_move_left=True
                snake_move_right=False
                if length_difference!=15:
                    t_x=snake_start_pos[0]
                    t_y=snake_start_pos[1]
                    turn_points.append((t_x,t_y))


            if event.key==pygame.K_RIGHT:
                snake_move_up=False
                snake_move_down=False
                snake_move_left=False
                snake_move_right=True
                if length_difference!=15:
                    t_x=snake_start_pos[0]
                    t_y=snake_start_pos[1]
                    turn_points.append((t_x,t_y))
                    

    #collision

    dis_s_n_f=dis(food_x,food_y,snake_start_pos[0],snake_start_pos[1])

    if dis_s_n_f<=15:
        if len(turn_points)!=0:
            if turn_points[0][0]==snake_end_pos[0]:
                if turn_points[0][1]<snake_end_pos[1]:
                    snake_end_pos[1]+=15
                elif turn_points[0][1]>snake_end_pos[1]:
                    snake_end_pos[1]-=15
            if turn_points[0][1]==snake_end_pos[1]:
                if turn_points[0][0]>snake_end_pos[0]:
                    snake_end_pos[0]-=15
                elif turn_points[0][0]<snake_end_pos[0]:
                    snake_end_pos[0]+=15
            length_difference+=15
        else:
            length_difference+=15

        food_random_rand=True
        
        

    sleep(0.003)

    
    pygame.display.update()