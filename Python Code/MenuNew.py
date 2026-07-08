import pygame 
import sys
import subprocess
import psutil

pygame.init()
pygame.mixer.init()

menu_sfx = pygame.mixer.Sound("F:\Python Code\Music\MenuSFX.mp3")
menu_select = pygame.mixer.Sound("F:\Python Code\Music\MenuSelect.mp3")

WHITE = (255, 255, 255)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)
BLACK = (0, 0, 0)

screen = pygame.display.set_mode((640, 480))
pygame.display.set_caption("Main Menu")

font = pygame.font.SysFont("sans-serif", 36)
highlight_font = pygame.font.SysFont("sans-serif", 36)

def drawMenu(choice):

    #draw rectangle
    screen.fill(BLACK)
    pygame.draw.rect(screen,WHITE,(150, 100, 340, 250),5,30)

    #title
    title = font.render("[ Main Menu ]",True,GREEN)
    screen.blit(title,(240, 120))

    #draw items
    item0 = font.render("Open File",True,WHITE)
    screen.blit(item0,(260, 170))
    item1 = font.render("Play Pong",True,WHITE)
    screen.blit(item1,(270, 210))
    item2 = font.render("Help",True,WHITE)
    screen.blit(item2,(290, 250))
    item3 = font.render("Exit",True,WHITE)
    screen.blit(item3,(290, 290))

    #highlight
    if(choice == 0):
        arrow = font.render("-->",True,GREEN)
        screen.blit(arrow,(210, 170))
        item_0 = highlight_font.render("Open File",True,GREEN)
        screen.blit(item_0,(260, 170))
    elif(choice == 1):
        arrow = font.render("-->",True,GREEN)
        screen.blit(arrow,(220, 210))
        item_1 = highlight_font.render("Play Pong",True,GREEN)
        screen.blit(item_1,(270, 210))
    elif(choice == 2):
        arrow = font.render("-->",True,GREEN)
        screen.blit(arrow,(240, 250))
        item_2 = highlight_font.render("Help",True,GREEN)
        screen.blit(item_2,(290, 250))
    elif(choice == 3):
        arrow = font.render("-->",True,GREEN)
        screen.blit(arrow,(240, 290))
        item_3 = highlight_font.render("Exit",True,GREEN)
        screen.blit(item_3,(290, 290))

process = None

def is_process_running(script_name):
    # Check if a specific Python script is running
    for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
        # Check for python processes running the script
        if 'python' in proc.info['name'].lower():
            if any(script_name in cmd for cmd in proc.info['cmdline']):
                return True
    return False

def main():

    choice = 0
    running = True

    while running:

        pygame.display.flip()
        drawMenu(choice)

        for event in pygame.event.get():
            if (event.type == pygame.KEYDOWN):
                if (event.key == pygame.K_DOWN):
                    menu_sfx.play()
                    choice += 1
                    if(choice > 3):
                        choice = 0
                elif(event.key == pygame.K_UP):
                    menu_sfx.play()
                    choice -= 1
                    if(choice < 0):
                        choice = 3
                elif(event.key == pygame.K_RETURN):
                    screen.fill(BLACK)
                    if choice == 0:
                        menu_select.play()
                        if is_process_running("AnalogClock.py"):
                            message = "File is already opened..."
                            print_message1 = font.render(message, True, GREEN)
                            screen.blit(print_message1, (350, 450))
                        else:
                            message = "Opening File..."
                            print_message1 = font.render(message, True, GREEN)
                            screen.blit(print_message1, (400, 450))
                            openfile1 = subprocess.Popen(["Python","F:\\Python Code\\AnalogClock.py"])
                    elif choice == 1:
                        menu_select.play()
                        if is_process_running("Pong.py"):
                            message = "File is already opened..."
                            print_message1 = font.render(message, True, GREEN)
                            screen.blit(print_message1, (350, 450))
                        else:
                            message = "Playing pong...."
                            print_message2 = font.render(message, True, GREEN)
                            screen.blit(print_message2, (360, 450))
                            openfile2 = subprocess.Popen(["Python","F:\\Python Code\\Pong.py"])
                    elif choice == 2:
                        menu_select.play()
                        message = "Service is unavailable..."
                        print_message3 = font.render(message, True, GREEN)
                        screen.blit(print_message3, (360, 450))
                    elif choice == 3:
                        menu_select.play()
                        message = "Exiting..."
                        print_message4 = font.render(message, True, GREEN)
                        screen.blit(print_message4, (510, 450))
                        
                        openfile1.terminate()
                        openfile2.terminate()
                        
                        running = False

                    pygame.display.flip()
                    pygame.time.delay(2000)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()








