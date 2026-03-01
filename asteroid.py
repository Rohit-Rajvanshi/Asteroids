from circleshape import CircleShape
from constants import *
from player import *
from logger import log_event
import random




class Asteroid(CircleShape):
    def __init__(self,x,y,radius):
        super().__init__(x,y,radius)
        self.position = (x,y)
        self.radius = radius

    def draw(self,screen):
        self.screen = screen
        pygame.draw.circle(self.screen,"white",self.position,self.radius,LINE_WIDTH)

    def update(self,dt):
        self.position += self.velocity * dt

    def split(self):
        pygame.sprite.Sprite.kill(self)
        if self.radius <= ASTEROID_MIN_RADIUS:
            return 
        else:
            log_event("asteroid_split")
            random_angle=(random.uniform(50,120))
            new_asteroid_one_rotated = pygame.math.Vector2.rotate(self.velocity,random_angle)
            new_asteroid_two_rotated = pygame.math.Vector2.rotate(-self.velocity,random_angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS      
            new_asteroid_one = Asteroid(self.position.x,self.position.y,new_radius)
            new_asteroid_two = Asteroid(self.position.x,self.position.y,new_radius)
            new_asteroid_one.velocity = new_asteroid_one_rotated * 1.2
            new_asteroid_two.velocity = new_asteroid_two_rotated * 1.2
            

        
