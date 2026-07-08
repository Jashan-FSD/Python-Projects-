import pygame, sys, math

def draw_arrow(surface, color, start, end, arrow_size=30, width=4):
    # Draw the line
    pygame.draw.line(surface, color, start, end, width)

    # Calculate the angle of the arrow
    angle = math.atan2(end[1] - start[1], end[0] - start[0])

    # Calculate the points for the arrowhead
    arrow_x1 = end[0] - arrow_size * math.cos(angle + math.pi / 6)
    arrow_y1 = end[1] - arrow_size * math.sin(angle + math.pi / 6)
    arrow_x2 = end[0] - arrow_size * math.cos(angle - math.pi / 6)
    arrow_y2 = end[1] - arrow_size * math.sin(angle - math.pi / 6)

    # Draw the arrowhead
    arrow_points = [(end[0], end[1]), (arrow_x1, arrow_y1), (arrow_x2, arrow_y2)]
    pygame.draw.polygon(surface, color, arrow_points)

    # Get the bounding rectangle for the arrow (including the arrowhead)
    arrow_rect = pygame.Rect(pygame.draw.polygon(surface, color, arrow_points))

    return arrow_rect

def main():
    
    pygame.init()

    # setting the screen height and width
    screen_width = 1000
    screen_height = 600
    screen = pygame.display.set_mode((screen_width,screen_height))
    pygame.display.set_caption("Shoot Arrow")

    #Fonts
    game_font = pygame.font.Font("freesansbold.ttf",40)

    # Colors
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    BLUE = (0, 0, 255)
    LIGHT_BLUE = (173, 216, 230)

    # Initial arrow position
    start_x = 100
    start_y = 300
    end_x = 200
    end_y = 300

    # Get the starting time
    start_time = pygame.time.get_ticks()

    # Delay duration in milliseconds
    delay = 3000  # 3 seconds

    #Hitting targets
    targets = 5
    
    #Total Lives
    lives = 3

    # defining objects
    wall = pygame.Rect(screen_width - 50, screen_height/2 - 70, 20, 70)

    # Movement speed
    arrow_speed = 5
    wall_speed = 1  # Speed of wall movement
    wall_direction = 1  # 1 means down, -1 means up

    wall_moving = True
    arrow_moving = False
    action_done = False
    running = True

    # Button settings
    button_font = pygame.font.SysFont(None, 40)
    button_text = button_font.render("RESET", True, WHITE)
    button_rect = pygame.Rect(120, 30, 110, 45)
        
    while running:
        
        pygame.display.flip()
        
        screen.fill(BLACK)  # Fill the screen with white
        
        if wall_moving:
            wall.y += wall_speed * wall_direction

        # Reverse direction if it hits the screen bounds
        if wall.top <= 0 or wall.bottom >= screen_height:
            wall_direction *= -1
        
        # Draw the arrow and get its bounding rectangle
        arrow_rect = draw_arrow(screen, WHITE, (start_x, start_y), (end_x, end_y))
        
        # Move the arrow when it's activated
        if arrow_moving:
            start_x += arrow_speed
            end_x += arrow_speed

        # Check for collision
        if arrow_rect.colliderect(wall):
            arrow_speed = 0
            wall_moving = False
            action_done = True
            
        # Check if the delay time has passed
        current_time = pygame.time.get_ticks()
            
        if action_done and current_time - start_time >= delay:
            wall_moving = True
            start_x = 100
            end_x = 200
            arrow_speed = 5
            arrow_moving = False
            action_done = False
            targets -= 1
                
            start_time = current_time  # Reset the timer
            
        score_text = game_font.render(f"Targets to Hit : {targets}",False,WHITE)
        screen.blit(score_text,(350,30))
        
        if targets == 0:
            game_text = game_font.render("Congratulations You Won the Game! ",False,WHITE)
            screen.blit(game_text,(150,100))
            
            wall_moving = False
            arrow_moving = False

        # Reset the arrow if it moves off the screen
        if start_x > screen_width:
            arrow_moving = False
            start_x = 100
            end_x = 200
            lives -= 1
            
        player_health_text = game_font.render(f"Lives : {lives}",False,WHITE)
        screen.blit(player_health_text,(750,30))
        
        if lives == 0: 
            lose_text = game_font.render("You Lose! ",False,WHITE)
            screen.blit(lose_text,(450,300))
            
            wall_moving = False
            arrow_moving = False

        pygame.draw.rect(screen,WHITE,wall)
        
        # Draw the button
        mouse_pos = pygame.mouse.get_pos()
        
        if button_rect.collidepoint(mouse_pos):
            pygame.draw.rect(screen, LIGHT_BLUE, button_rect)
        else:
            pygame.draw.rect(screen, BLUE, button_rect)
            
        screen.blit(button_text, (button_rect.x + 10, button_rect.y + 10))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                sys.exit()
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if button_rect.collidepoint(event.pos):
                    main()
                
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not arrow_moving:
                    arrow_moving = True


if __name__ == "__main__":
    main()

























