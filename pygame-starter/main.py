

#first run:(cd pygame-starter) then run this in pygame starter:(bash dev.sh) then go to ports and make it public and lastly click the link.

# this file draws a black screen on the browser with a set number of pixels, sets the tick speed, and refreshes the screen. The variables used are: (Width:X pixels,Height:Y pixels,Screen:displays the screen based on width and hight,
import asyncio 
# only here for sleep comand.
import pygame
# allows for draw commands (also in file system.py)
import crashscreen  
# shows errors on the game screen and in the terminal
global features
from system import features
# adds fetures from system.py

WIDTH, HEIGHT = 640, 400
# pixels on the screen



async def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Trillium starter")
    clock = pygame.time.Clock()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False  
        features()

        screen.fill((0, 0, 0))
        # fills screen with chosen color (black)
        pygame.display.flip()
        # resets the screen
        clock.tick(60)
        # tick every 60 milliseconds
        await asyncio.sleep(0)  

    pygame.quit()

asyncio.run(crashscreen.guard(main))


# /Bug [screen doesn't apear] /not fixed
# /Bug [no sircle(in system.py)] /not fixed
#dec 1 2026: screen is broken (can't import pygame might be something to do with paygame-starter.apk

