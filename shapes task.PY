import pygame

pygame.init()

WIDTH = 400
HEIGHT = 400

screen = pygame.display.set_mode((WIDTH,HEIGHT))

WHITE = (255,255,255)
GREEN = (0,255,0)
ORANGE = (255,165,0)
BLUE = (0,0,255)

screen.fill(WHITE)

pygame.draw.rect(screen,ORANGE,(0,0,400,100))
pygame.draw.rect(screen,GREEN,(0,300,400,100))
pygame.draw.circle(screen,BLUE,(200,200),100)

pygame.display.flip()

pygame.time.wait(10000)
