import sys
import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import *
def main():
	pygame.init()
	print ("Starting Asteroids!")
	print ("Screen width:", SCREEN_WIDTH)
	print ("Screen height:", SCREEN_HEIGHT)
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	clock = pygame.time.Clock()
	dt = 0
	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	asteroids = pygame.sprite.Group()
	Player.containers = (updatable, drawable)
	Asteroid.containers = (asteroids, updatable, drawable)
	player = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
	AsteroidField.containers = (updatable)
	field = AsteroidField()

	while True:
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return

		dt = clock.tick(60) / 1000

		updatable.update(dt)
		for asteroid in asteroids:
			if asteroid.collisions_with(player):
				print("Game over!")
				sys.exit()

		screen.fill("black")

		for sprite in drawable:
			sprite.draw(screen)
		pygame.display.flip()

if __name__ == "__main__":
    main()
