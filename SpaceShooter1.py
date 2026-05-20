import pygame
import random
pygame.init()

pygame.mixer.init()
pygame.mixer.music.load("gameMusic.mp3")
pygame.mixer.music.play(-1)

screen = pygame.display.set_mode((1200,650))
Width , Height = 1200 , 650
clock = pygame.time.Clock()

BackgroundImage = pygame.image.load("space2.png")
ScaledBackground = pygame.transform.scale(BackgroundImage.convert_alpha(), (Width, Height))
ScaledBackgroundRect = ScaledBackground.get_rect(topleft=(0,0))

SpaceShipImage = pygame.image.load("spaceship.png")
ScaledSpaceShip = pygame.transform.scale(SpaceShipImage.convert_alpha(),(50,50))
ScaledSpaceShipImageRect = ScaledSpaceShip.get_rect(center=(600,500))

AlienImage = pygame.image.load("alien1.png")
ScaledAlienImage = pygame.transform.scale(AlienImage.convert_alpha(),(50,50))
ScaledAlienImageRect = ScaledAlienImage.get_rect(center=(600,50))

SpaceShipLaserImage = pygame.image.load("laser.png")
ScaledSpaceShipLaserImage = pygame.transform.scale(SpaceShipLaserImage.convert_alpha(),(10,10))
ScaledSpaceShipLaserImageRect = ScaledSpaceShipLaserImage.get_rect(center=(600,500))

AlienLaserImage = pygame.image.load("laserRed.png")
ScaledAlienLaserImage = pygame.transform.scale(AlienLaserImage.convert_alpha(),(10,10))
ScaledAlienLaserImageRect = ScaledAlienLaserImage.get_rect(center=(600,50))

heart = pygame.image.load("heart.png")
Scaledheart = pygame.transform.scale(heart.convert_alpha(),(20,20))
ScaledheartRect = Scaledheart.get_rect(topleft=(20,100))

font_big = pygame.font.Font(None, 48)
font_small = pygame.font.Font(None, 38)

running = True
game_mode = 2
player_vel = 10
enemy_vel = 5
alienCooldown = 60
alienLasers = []
SpaceShipLasers = []
SpaceShipCooldown = 1
score = 0 
Health = 3  

while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        if event.type == pygame.KEYDOWN: 
            if event.key == pygame.K_SPACE:
                if SpaceShipCooldown <= 0 :
                    SpaceShipLasers.append(ScaledSpaceShipLaserImage.get_rect(midbottom = (ScaledSpaceShipImageRect.midtop)))
                    SpaceShipCooldown = 1
            if event.key == pygame.K_SPACE:
                if game_mode in (0, 2):
                    ScaledAlienLaserImageRect.y = 650
                    ScaledSpaceShipImageRect.x = 600
                    ScaledSpaceShipImageRect.y = 500
                    ScaledAlienImageRect.x = 600
                    ScaledAlienImageRect.y = 100
                    score = 0 
                    alienLasers.clear()
                    SpaceShipLasers.clear()
                    Health = 3   # 🔥 fixed here
                    game_mode = 1

        
     


    if game_mode == 2:
        title = font_big.render("Press SPACE to Start", True, "Red")
        titleRect = title.get_rect(center=(600,325))
        screen.blit(ScaledBackground,ScaledBackgroundRect)
        screen.blit(title,titleRect) 
    elif game_mode == 1:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a] and ScaledSpaceShipImageRect.x > 0:
            ScaledSpaceShipImageRect.x -= player_vel
        if keys[pygame.K_d] and ScaledSpaceShipImageRect.x + 50 < Width:
            ScaledSpaceShipImageRect.x += player_vel
        if keys[pygame.K_w] and ScaledSpaceShipImageRect.y > 0:
            ScaledSpaceShipImageRect.y -= player_vel
        if keys[pygame.K_s] and ScaledSpaceShipImageRect.y + 50 < Height:
            ScaledSpaceShipImageRect.y += player_vel
        
        Score = font_small.render("Score is "+ str(score), True, "white")
        ScoreRect = Score.get_rect(center=(1100, 30))


        
            
        if ScaledAlienImageRect.y > 650:
            Health -= 1
            ScaledAlienImageRect.y = 100

        if Health <= 0:
            game_mode = 0
            

        ScaledAlienLaserImageRect.y+=5
        if ScaledAlienLaserImageRect.y > 650:
            ScaledAlienLaserImageRect.x = ScaledAlienImageRect.x + 25
            ScaledAlienLaserImageRect.y = ScaledAlienImageRect.y + 50

        ScaledAlienImageRect.x += enemy_vel
        if ScaledAlienImageRect.x + 50 > Width:
            ScaledAlienImageRect.y += 50
            enemy_vel = -5
        if ScaledAlienImageRect.x < 0:
            ScaledAlienImageRect.y += 50
            enemy_vel = 5
        
        alienCooldown-= 1
        if alienCooldown == 0:
            alienLasers.append(ScaledAlienLaserImage.get_rect(midtop = (ScaledAlienImageRect.midbottom)))
            alienCooldown = 60

        SpaceShipCooldown-= 1
        
        for SpaceLasers in SpaceShipLasers:
            SpaceLasers.y -= 10
            if SpaceLasers.colliderect(ScaledAlienImageRect):
                ScaledAlienImageRect = ScaledAlienImage.get_rect(center=(600,50))
                SpaceShipLasers.remove(SpaceLasers)
                score += 10

        for lasers in alienLasers:
            lasers.y += 5
            if lasers.colliderect(ScaledSpaceShipImageRect):
                alienLasers.remove(lasers)
                Health-=1 

        if ScaledSpaceShipImageRect.colliderect(ScaledAlienImageRect):
            game_mode = 0
            
        screen.blit(ScaledBackground,ScaledBackgroundRect)
        for lasers in alienLasers:
            screen.blit(ScaledAlienLaserImage, lasers )
             
        for SpaceLasers in SpaceShipLasers:
            screen.blit(ScaledSpaceShipLaserImage, SpaceLasers)
        for i in range(Health):
            screen.blit(Scaledheart, (40 +i*25, 30))
        screen.blit(ScaledSpaceShip,ScaledSpaceShipImageRect)
        screen.blit(ScaledAlienImage,ScaledAlienImageRect)
        screen.blit(ScaledAlienImage,ScaledAlienImageRect)
        screen.blit(Score, ScoreRect)
         
    elif game_mode == 0:
        GameoverTitle = font_big.render("GameOver", True, "white")
        GameoverTitleRect = GameoverTitle.get_rect(center=(600,325))
        ScoreTitle = font_big.render("Score is "+ str(score), True, "white")
        ScoreTitleRect = ScoreTitle.get_rect(center=(600, 265))
        title = font_big.render("Press Space to Retart", True, "white")
        titleRect = title.get_rect(center=(600,380))
        screen.blit(ScaledBackground,ScaledBackgroundRect)
        screen.blit(title,titleRect) 
        screen.blit(ScoreTitle,ScoreTitleRect)
        screen.blit(GameoverTitle,GameoverTitleRect)

        
    pygame.display.flip()
pygame.quit()