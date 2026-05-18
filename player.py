from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_TURN_SPEED, PLAYER_SPEED, SHOT_RADIUS, PLAYER_SHOOT_SPEED, PLAYER_SHOOT_COOLDOWN_SECONDS, PLAYER_HEALTH
from circleshape import CircleShape
from shot import Shot
import pygame

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x,y, PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cooldown = 0
        self.health = PLAYER_HEALTH
        self.damge_cooldown = 0

    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        
        return [a, b, c]

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)
    
    def rotate(self, dt):
        self.rotation += (PLAYER_TURN_SPEED * dt)
    
    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        
        self.position += rotated_with_speed_vector


    def update(self, dt):
        self.shot_cooldown -= dt
        self.damge_cooldown -= dt
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(dt * -1)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(dt * -1)
        if keys[pygame.K_SPACE]:
            if self.shot_cooldown > 0:
                pass
            else:
                self.shot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS
                self.shoot()
        
        
        
    
    def shoot(self):
        
        shot = Shot(self.position.x, self.position.y, SHOT_RADIUS)
        unit_vector = pygame.Vector2(0, 1).rotate(self.rotation)        
        shot.velocity = unit_vector * PLAYER_SHOOT_SPEED
        
    def take_damage(self, amount):
        if self.damge_cooldown > 0:
            pass
        else:
            self.damge_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS * 3
            self.health -= amount
            