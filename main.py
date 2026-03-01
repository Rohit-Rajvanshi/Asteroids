import pygame
import sys
from constants import *
from logger import log_state , log_event
from circleshape import CircleShape
from player import Player
from asteroid import Asteroid 
from asteroidfield import AsteroidField
from shot import Shot

def main():
    pygame.init()
    print(f"""Starting Asteroids with pygame version:{pygame.version.ver}
    Screen width: {SCREEN_WIDTH}
    Screen height: {SCREEN_HEIGHT}""")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    updatable= pygame.sprite.Group()
    drawable= pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()


    Player.containers = (updatable , drawable)
    Asteroid.containers = (asteroids,updatable,drawable)
    AsteroidField.containers = (updatable)
    Shot.containers=(shots,updatable,drawable)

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
        for astr in asteroids:
            if  astr.collides_with(s_player) == True:
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for astr in asteroids:
            for bullet_hit in shots:
                if  astr.collides_with(bullet_hit) == True:
                    log_event("asteroid_shot")
                    astr.split()
                    pygame.sprite.Sprite.kill(bullet_hit)

        













































if __name__ == "__main__":
    main()
