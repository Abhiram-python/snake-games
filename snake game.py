import pygame
import random
from math import sqrt
from time import sleep

pygame.init()

win=pygame.display.set_mode((800,500))

pygame.display.set_caption("snake game")

run=True

food_random_rand=True

head_x=400
head_y=250

head_move_up=False
head_move_right=False
head_move_left=False
head_move_down=False

snake_body=[]
snake_body_turn=[]

game_run=True

font=pygame.font.Font("freesansbold.ttf",20)

high_score=0

def dis(x1,y1,x2,y2):
    return sqrt((x2-x1)*(x2-x1)+(y2-y1)*(y2-y1))

while run==True:

    if game_run==True:
        win.fill((0,0,0))

        #border

        pygame.draw.line(win,(255,255,255),(10+30,10+30),(10+30,490-30))
        pygame.draw.line(win,(255,255,255),(790-30,10+30),(790-30,490-30))
        pygame.draw.line(win,(255,255,255),(10+30,10+30),(790-30,10+30))
        pygame.draw.line(win,(255,255,255),(10+30,490-30),(790-30,490-30))

        #score

        SCORE=font.render(f"Score:{len(snake_body)}                     H Score:{high_score}",True,(255,255,255))
        win.blit(SCORE,(250,10))

        if high_score<len(snake_body):
            high_score=len(snake_body)

        #food

        if food_random_rand==True:
            food_x=random.randint(50,750)
            food_y=random.randint(50,450)
            food_random_rand=False

        pygame.draw.circle(win,(255,0,0),(food_x,food_y),10)

        #body

        pygame.draw.circle(win,(0,0,255),(head_x,head_y),10)

        for c in snake_body:
            pygame.draw.circle(win,(0,255,255),(c),10)

        #collision

        dis_b_f_h=dis(food_x,food_y,head_x,head_y)

        if dis_b_f_h<=20:
            food_random_rand=True
            if len(snake_body)!=0:
                if len(snake_body_turn[len(snake_body_turn)-1])!=0:
                    if snake_body[len(snake_body)-1][0]==snake_body_turn[len(snake_body_turn)-1][0][0]:
                        if snake_body[len(snake_body)-1][1]>snake_body_turn[len(snake_body_turn)-1][0][1]:
                            snake_body.append([snake_body[len(snake_body)-1][0],snake_body[len(snake_body)-1][1]+20])
                            snake_body_turn.append([])
                            for h in snake_body_turn[len(snake_body_turn)-2]:
                                snake_body_turn[len(snake_body_turn)-1].append(h)

                        elif snake_body[len(snake_body)-1][1]<snake_body_turn[len(snake_body_turn)-1][0][1]:
                            snake_body.append([snake_body[len(snake_body)-1][0],snake_body[len(snake_body)-1][1]-20])
                            snake_body_turn.append([])
                            for h in snake_body_turn[len(snake_body_turn)-2]:
                                snake_body_turn[len(snake_body_turn)-1].append(h)

                    elif snake_body[len(snake_body)-1][1]==snake_body_turn[len(snake_body_turn)-1][0][1]:
                        if snake_body[len(snake_body)-1][0]>snake_body_turn[len(snake_body_turn)-1][0][0]:
                            snake_body.append([snake_body[len(snake_body)-1][0]+20,snake_body[len(snake_body)-1][1]])
                            snake_body_turn.append([])
                            for h in snake_body_turn[len(snake_body_turn)-2]:
                                snake_body_turn[len(snake_body_turn)-1].append(h)

                        elif snake_body[len(snake_body)-1][0]<snake_body_turn[len(snake_body_turn)-1][0][0]:
                            snake_body.append([snake_body[len(snake_body)-1][0]-20,snake_body[len(snake_body)-1][1]])
                            snake_body_turn.append([])
                            for h in snake_body_turn[len(snake_body_turn)-2]:
                                snake_body_turn[len(snake_body_turn)-1].append(h)

                else:
                    if head_move_up==True:
                        snake_body.append([snake_body[len(snake_body)-1][0],snake_body[len(snake_body)-1][1]+20])
                    elif head_move_down==True:
                        snake_body.append([snake_body[len(snake_body)-1][0],snake_body[len(snake_body)-1][1]-20])
                    elif head_move_left==True:
                        snake_body.append([snake_body[len(snake_body)-1][0]+20,snake_body[len(snake_body)-1][1]])
                    elif head_move_right==True:
                        snake_body.append([snake_body[len(snake_body)-1][0]-20,snake_body[len(snake_body)-1][1]])
                    snake_body_turn.append([])
            else:
                if head_move_up==True:
                    snake_body.append([head_x,head_y+20])
                elif head_move_down==True:
                    snake_body.append([head_x,head_y-20])
                elif head_move_left==True:
                    snake_body.append([head_x+20,head_y])
                elif head_move_right==True:
                    snake_body.append([head_x-20,head_y])
                snake_body_turn.append([])

        #movement

        for u in range(len(snake_body_turn)):
            if len(snake_body_turn[u])!=0:
                if snake_body[u][0]==snake_body_turn[u][0][0]:
                    if snake_body[u][1]>snake_body_turn[u][0][1]:
                        snake_body[u][1]-=1
                    elif snake_body[u][1]<snake_body_turn[u][0][1]:
                        snake_body[u][1]+=1
                elif snake_body[u][1]==snake_body_turn[u][0][1]:
                    if snake_body[u][0]>snake_body_turn[u][0][0]:
                        snake_body[u][0]-=1
                    elif snake_body[u][0]<snake_body_turn[u][0][0]:
                        snake_body[u][0]+=1

                if list(snake_body_turn[u][0])==snake_body[u]:
                    snake_body_turn[u].pop(0)

            else:
                if head_move_up==True:
                    snake_body[u][1]-=1
                elif head_move_down==True:
                    snake_body[u][1]+=1
                elif head_move_left==True:
                    snake_body[u][0]-=1
                elif head_move_right==True:
                    snake_body[u][0]+=1

        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                run=False
            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_UP or event.key==pygame.K_w:
                    if len(snake_body)!=0:
                        if head_move_down==False:
                            head_move_up=True
                            head_move_down=False
                            head_move_left=False
                            head_move_right=False
                    else:
                        head_move_up=True
                        head_move_down=False
                        head_move_left=False
                        head_move_right=False

                    for li in snake_body_turn:
                        li.append((head_x,head_y))

                if event.key==pygame.K_DOWN or event.key==pygame.K_s:
                    if len(snake_body)!=0:
                        if head_move_up==False:
                            head_move_down=True
                            head_move_left=False
                            head_move_right=False
                            head_move_up=False
                    else:
                        head_move_down=True
                        head_move_left=False
                        head_move_right=False
                        head_move_up=False

                    for li in snake_body_turn:
                        li.append((head_x,head_y))

                if event.key==pygame.K_LEFT or event.key==pygame.K_a:
                    if len(snake_body)!=0:
                        if head_move_right==False:
                            head_move_left=True
                            head_move_up=False
                            head_move_down=False
                            head_move_right=False
                    else:
                        head_move_left=True
                        head_move_up=False
                        head_move_down=False
                        head_move_right=False

                    for li in snake_body_turn:
                        li.append((head_x,head_y))

                if event.key==pygame.K_RIGHT or event.key==pygame.K_d:
                    if len(snake_body)!=0:
                        if head_move_left==False:
                            head_move_right=True
                            head_move_left=False
                            head_move_up=False
                            head_move_down=False
                    else:
                        head_move_right=True
                        head_move_left=False
                        head_move_up=False
                        head_move_down=False

                    for li in snake_body_turn:
                        li.append((head_x,head_y))

        if head_move_up==True:
            head_y-=1
        elif head_move_down==True:
            head_y+=1
        elif head_move_left==True:
            head_x-=1
        elif head_move_right==True:
            head_x+=1
        
        if head_x<=50:
            head_x=50
            game_run=False
        if head_x>=750:
            head_x=750
            game_run=False
        if head_y<=50:
            head_y=50
            game_run=False
        if head_y>=450:
            head_y=450
            game_run=False

        for c in snake_body:
            dis_c_h=dis(c[0],c[1],head_x,head_y)

            if dis_c_h<10:
                game_run=False

    else:

        pygame.draw.rect(win,(0,0,0),pygame.Rect(250,200,300,100))

        pygame.draw.line(win,(255,255,255),(250,200),(550,200))
        pygame.draw.line(win,(255,255,255),(250,300),(550,300))
        pygame.draw.line(win,(255,255,255),(250,200),(250,300))
        pygame.draw.line(win,(255,255,255),(550,200),(550,300))


        Score=font.render(f"Score:{len(snake_body)}     H Score:{high_score}",True,(255,255,255))
        win.blit(Score,(300,220))
        restart=font.render("restart",True,(255,255,255))

        pygame.draw.line(win,(255,255,255),(342,258),(342,283))
        pygame.draw.line(win,(255,255,255),(442,258),(442,283))
        pygame.draw.line(win,(255,255,255),(342,258),(442,258))
        pygame.draw.line(win,(255,255,255),(342,283),(442,283))

        win.blit(restart,(360,260))

        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                run=False
            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_SPACE:
                    head_x=400
                    head_y=250
                    snake_body=[]
                    snake_body_turn=[]
                    head_move_down=False
                    head_move_up=False
                    head_move_left=False
                    head_move_right=False
                    game_run=True
                    food_random_rand=True
    
    sleep(0.003)

    pygame.display.update()