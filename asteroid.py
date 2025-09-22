import pygame
import random
from circleshape import CircleShape
from constants import *

class Asteroid(CircleShape):
	def __init__(self, x, y, radius):
		super().__init__(x, y, radius)
		self.radius = radius

	def draw(self, screen):
		center = (int(self.position.x), int(self.position.y))
		pygame.draw.circle(screen, "white", center, self.radius, 2)

	def update(self, dt):
		self.position += self.velocity * dt

	def split(self):
		self.kill()
		if self.radius <= ASTEROID_MIN_RADIUS:
			return
		else:
			angle = random.uniform(20, 50)
			new_radius = self.radius - ASTEROID_MIN_RADIUS
			v1 = self.velocity.rotate(angle)
			v2 = self.velocity.rotate(-angle)
			x, y = self.position.x, self.position.y
			a1 = Asteroid(x, y, new_radius)
			a2 = Asteroid(x, y, new_radius)
			a1.velocity = v1 * 1.2
			a2.velocity = v2 * 1.2
