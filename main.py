import pygame
from constants import *
from logger import log_state
from player import Player
from asteroid import Asteroid 
from asteroidfield import AsteroidField

def main():
    pygame.init()
    print(f"""Starting Asteroids with pygame version:{pygame.version.ver}
    Screen width: {SCREEN_WIDTH}
    Screen height: {SCREEN_HEIGHT}""")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    updatable= pygame.sprite.Group()
    drawable= pygame.sprite.Group()
    Player.containers = (updatable , drawable)
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids,updatable,drawable)
    AsteroidField.containers = (updatable)

    Clock = pygame.time.Clock()
    dt = 0
    s_player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    asteroid_field = AsteroidField()

    



    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 
        

        screen.fill(color="black")
        for drw in drawable:
            drw.draw(screen)
        pygame.display.flip()
        dt = Clock.tick(60)/1000
        updatable.update(dt)



        













































if __name__ == "__main__":
    main()
