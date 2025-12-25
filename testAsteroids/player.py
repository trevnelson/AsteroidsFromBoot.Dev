import pygame
import constants
from circleshape import CircleShape
from shot import Shot

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, constants.PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cooldown = 0

    pass

    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
#       points = triangle(self)
        pygame.draw.polygon(screen, "white", self.triangle(), constants.LINE_WIDTH)
        pass

    def rotate(self, dt):
        self.rotation += constants.PLAYER_TURN_SPEED * dt
        pass

    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * constants.PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector
        pass

    def shoot(self):
        if self.shot_cooldown > 0:
            pass
        else:
            self.shot_cooldown = constants.PLAYER_SHOOT_COOLDOWN_SECONDS
            shot = Shot(self.position.x, self.position.y, constants.SHOT_RADIUS)
            shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation)*constants.PLAYER_SHOOT_SPEED
        pass

    def update(self, dt):
        keys = pygame.key.get_pressed()

        self.shot_cooldown -= dt

        if keys[pygame.K_a]:
            self.rotate(dt * -1)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(dt * -1)
        if keys[pygame.K_SPACE]:
           self.shoot()
        pass
