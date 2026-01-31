import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player

def main():
    pygame.init()
    clock = pygame.time.Clock()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    dt = 0
    

    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return   

        # Update game objects
        player.update(dt)   

        # Drawing
        screen.fill("black")
        player.draw(screen)  
        pygame.display.flip()

        # Limit frame rate to 60 FPS
        dt = clock.tick(60) / 1000

    
if __name__ == "__main__":
    main()
