import sys
import pygame
import constants

def main_menu(screen):
    font = pygame.font.SysFont(None, 64)
    clock = pygame.time.Clock()

    while True:
        screen.fill("black")

        # Render menu text
        title = font.render("MasterRoids", True, "white")
        new_game = font.render("New Game  [N]", True, "white")
        high_scores = font.render("Highscores  [L]", True, "white")
        exit_game = font.render("Exit  [Q]", True, "white")

        screen.blit(title, (constants.SCREEN_WIDTH // 2 - title.get_width() // 2, 150))
        screen.blit(new_game, (constants.SCREEN_WIDTH // 2 - new_game.get_width() // 2, 300))
        screen.blit(high_scores, (constants.SCREEN_WIDTH // 2 - high_scores.get_width() // 2, 380))
        screen.blit(exit_game, (constants.SCREEN_WIDTH // 2 - exit_game.get_width() // 2, 460))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_n:
                    return  # proceed to game
                if event.key == pygame.K_q:
                    sys.exit()

        clock.tick(30)

#def leaderboard(screen):
#highscores neuzbaigtas