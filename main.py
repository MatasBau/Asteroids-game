import pygame
import sys
import os
import constants 
from logger import log_state, log_event
from player import Player
from circleshape import CircleShape
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from menu import main_menu

def main():
    pygame.init()
    info = pygame.display.Info()
    #SCREEN_WIDTH = info.current_w
    #SCREEN_HEIGHT = info.current_h
    pygame.mixer.init()
    base_path = os.path.dirname(__file__)
    music_path = os.path.join(base_path, "AdhesiveWombat - Night Shade.mp3")
    pygame.mixer.music.load(music_path)
    pygame.mixer.music.play(-1)
    #screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
    constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT = screen.get_size()
    while True:
        main_menu(screen)
        run_game(screen)
    
    """
    main_menu(screen)
    my_clock = pygame.time.Clock()
    dt = 0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)
    asteroidfield = AsteroidField()
    player1 = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT /2)
    while True:
        dt = my_clock.tick(60) /1000
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        background = pygame.image.load("bg.jpg").convert()
        background = pygame.transform.scale(background, (1920, 1080))
        #screen.fill("black")
        screen.blit(background, (0, 0))
        updatable.update(dt)
        for roid in asteroids:
            if roid.collides_with(player1):
                log_event("player_hit")
                print("Game over!")
                main_menu(screen)
            for shot in shots:
                if shot.collides_with(roid):
                    log_event("asteroid_shot")
                    roid.split()
                    shot.kill()
        for item in drawable: 
            item.draw(screen)
        pygame.display.flip()
"""

def run_game(screen):
    clock = pygame.time.Clock()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = updatable
    asteroid_field = AsteroidField()
    Player.containers = (updatable, drawable)
    player = Player(constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2)
    dt = 0
    score = 0
    font = pygame.font.SysFont(None, 36)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
        asteroid_field.multiplier = get_multiplier(score)
        updatable.update(dt)

        for asteroid in asteroids:
            if asteroid.collides_with(player):
                return  # back to menu, don't sys.exit()

            for shot in shots:
                if asteroid.collides_with(shot):
                    shot.kill()
                    asteroid.split()
                    score += 10
        background = pygame.image.load("bg.jpg").convert()
        background = pygame.transform.scale(background, (constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
        screen.blit(background, (0, 0))
        score_surface = font.render(f"Score: {score}", True, "white")
        screen.blit(score_surface, (10, 10))  # 10px padding from top-left
        #test_surface = font.render(f"TEST: {(get_multiplier(score), score)}", True, "white")
        #screen.blit(test_surface, (10, 45))  
        for obj in drawable:
            obj.draw(screen)
        pygame.display.flip()

        dt = clock.tick(60) / 1000
        
def get_multiplier(score):
    tier = score // 100
    return 1.1 ** tier


if __name__ == "__main__":
    main()
