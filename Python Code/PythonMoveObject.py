import pygame

pygame.init()

win = pygame.display.set_mode((600,600))

pygame.display.set_caption("Moving Rectangle")

x = 200
y = 200

width = 100
height = 100

vel = 10

run = True


while run:
   
   pygame.time.delay(10)
   
   for event in pygame.event.get():
       
       keys = pygame.key.get_pressed()
       
       if keys[pygame.K_LEFT] and x > 0:
           x -= vel
        
       if keys[pygame.K_RIGHT] and x < 600 - width:
           x += vel
       
       if keys[pygame.K_UP] and y > 0:
           y -= vel
       
       if keys[pygame.K_DOWN] and y < 600 - height:
           y += vel
       
       if keys[pygame.K_q]:
           run = False 

       win.fill((0,0,0))
       
       pygame.draw.rect(win, (0,0,225), (x,y,width,height))
       
       pygame.display.update()

pygame.quit()























