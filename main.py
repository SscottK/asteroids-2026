import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
import sys

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, drawable, updatable)
    asteroidfield = AsteroidField()    
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    font = pygame.font.Font(None, 36)
    player_score = 0
    
    
    while True:              
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                player.take_damage(10)
                log_event(f"player_hit: {player.health}")
                if player.health <= 0:
                    print("Game over!")
                    sys.exit()
        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    player_score += asteroid.split()
                    shot.kill()
        for renderable in drawable:
            renderable.draw(screen)
        score_label = f"Score: {player_score}"
        health_label = f"Health: {player.health}"
        score_surface = font.render(score_label, True, (255, 255, 255))
        health_surface = font.render(health_label, True, (255, 255, 255))
        screen.blit(score_surface, (20, 20))
        screen.blit(health_surface, (SCREEN_WIDTH - 150, 20))
        pygame.display.flip()        
        log_state() 
        dt = clock.tick(60) / 1000
        
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
