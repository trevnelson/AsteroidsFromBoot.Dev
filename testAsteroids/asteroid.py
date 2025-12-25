import pygame
import constants
from circleshape import CircleShape
import random
from logger import log_event
 
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    pass

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, constants.LINE_WIDTH)
        pass

    def update(self, dt):
        self.position += self.velocity * dt
        pass

    def collides_with(self, other):
        if self.position.distance_to(other.position) <= (self.radius + other.radius):
            return True
        return False

    def split(self):
        self.kill()
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        babyA = Asteroid(self.position.x, self.position.y, self.radius - constants.ASTEROID_MIN_RADIUS)
        babyA.velocity = self.velocity.rotate(angle) * 1.2
        babyB = Asteroid(self.position.x, self.position.y, self.radius - constants.ASTEROID_MIN_RADIUS)
        babyB.velocity = self.velocity.rotate(angle*-1) * 1.2
        pass
