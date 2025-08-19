import pygame
import sys

pygame.init()

screen=pygame.display.set_mode((500,500))

pygame.display.set_caption("pong")

clock = pygame.time.Clock()

#game variables

running=True
color=(255,255,255)
radius = 10
paddle_speed=5
game_over=False
score=0
ball_speed=4
score_area_height=50

#game objects
paddle=pygame.Rect(20,200,10,100)
ball=pygame.Rect(250,250+score_area_height,15,15)
ball_dx,ball_dy=ball_speed,ball_speed
font = pygame.font.Font(None,74)
small_font=pygame.font.Font(None,36)

while running:

    if not game_over:

        clock.tick(60)
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                running=False

        #inputs
        keys=pygame.key.get_pressed()
        if keys[pygame.K_w] and paddle.top>score_area_height:
            paddle.y -= paddle_speed
        if keys[pygame.K_s] and paddle.bottom<500:
            paddle.y +=paddle_speed

        #move ball
        ball.x +=ball_dx
        ball.y+=ball_dy

        #bounce off walls
        if ball.top <=score_area_height or ball.bottom >=500:
            ball_dy*=-1
        if ball.colliderect(paddle):
            score +=1
            ball_dx*=-1
            ball_dx=ball_dx+1
            ball_dy=ball_dy+1
        if ball.right>=500:
            #ball.x,ball.y=250,250
            ball_dx*=-1
        if ball.left<=0:
            game_over=True
        

        #Drawing 
        screen.fill((0,0,0))
        pygame.draw.rect(screen,color,paddle)
        pygame.draw.ellipse(screen,color,ball)
        score_font = pygame.font.Font(None,36)
        score_text = score_font.render(f"Score:{score}",True,(255,255,255))
        screen.blit(score_text,(10,10))
        pygame.draw.line(screen,(100,100,100),(0,score_area_height),(500,score_area_height))
        pygame.display.flip()

        
    else:

        for event in pygame.event.get():
            if event.type ==pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    game_over = False
                    ball.x,ball.y=250,250
                    ball_dx,ball_dy = 4,4
                    paddle.y=200
                    score=0
                if event.key ==pygame.K_q:
                    pygame.quit()
                    sys.exit()

        screen.fill((0,0,0))
        text = font.render("Game over",True,(255,0,0))
        screen.blit(text,(125,200))
        retry = small_font.render("Press R to Restart or Q to Quit",True,(255,255,255))
        screen.blit(retry,(75,300))
        pygame.display.flip()
    clock.tick(60)


pygame.quit()
sys.exit()




    

