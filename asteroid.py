import pygame
import random

from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            "white",
            self.position,
            self.radius,
            LINE_WIDTH,
        )

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        # This asteroid is always destroyed
        self.kill()

        # Small asteroid? nothing to split
        if self.radius <= ASTEROID_MIN_RADIUS:
            return

        # Log split event
        log_event("asteroid_split")

        # Random split angle
        angle = random.uniform(20, 50)

        # Rotate velocity both directions
        v1 = self.velocity.rotate(angle)
        v2 = self.velocity.rotate(-angle)

        # Smaller size
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        # Spawn two new asteroids
        a1 = Asteroid(self.position.x, self.position.y, new_radius)
        a2 = Asteroid(self.position.x, self.position.y, new_radius)

        # Faster movement
        a1.velocity = v1 * 1.2
        a2.velocity = v2 * 1.2