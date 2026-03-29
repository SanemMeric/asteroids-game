import pygame
import sys
from constants import *
from logger import log_state
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from logger import log_event
from circleshape import CircleShape
from shot import Shot

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock=pygame.time.Clock()
    dt=0
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    player=Player(x,y,PLAYER_RADIUS)

    asteroids=pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)

    asteroidfield=pygame.sprite.Group()
    AsteroidField.containers = (asteroidfield, updatable)
    AsteroidFieldObj=AsteroidField()

    shots = pygame.sprite.Group()
    Shot.containers = (shots,drawable,updatable)

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        updatable.update(dt)

        for ast in asteroids:
            if CircleShape.collides_with(ast,player) == True:
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        for ast in asteroids:
            for bullet in shots:
                if CircleShape.collides_with(ast,bullet) == True:
                    log_event("asteroid_shot")
                    bullet.kill()
                    ast.split()

        for obj in drawable:
            obj.draw(screen)
        pygame.display.flip()
        delta=clock.tick(60)
        dt=delta/1000
        #print(dt)


    VERSION=pygame.version.ver
    print(f"Starting Asteroids with pygame version: {VERSION}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")






if __name__ == "__main__":
    main()
