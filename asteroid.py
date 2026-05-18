from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import random
import pygame

class Asteroid(CircleShape):
    
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
         

    def draw(self, screen):        
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):        
        self.position += self.velocity * dt

    def split(self):
        if self.radius == 60:
            points = 20
        elif self.radius == 40:
            points = 50
        elif self.radius == 20:
            points = 100
        
        
        if self.radius <= ASTEROID_MIN_RADIUS:
            log_event(f"points: {points}")
            self.kill()
            return points
        self.kill()
        log_event("asteroid_split")
        log_event(f"points: {points}")
        
        angle = random.uniform(20, 50)
        rotate1 = self.velocity.rotate(angle)
        rotate2 = self.velocity.rotate(angle * -1) 
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid1.velocity = rotate1 * 1.2
        asteroid2.velocity = rotate2 * 1.2
        return points

        '''
        
        add 2 upgrades - bullet speed, shot multiplier(1-2-3)
        ''' 
