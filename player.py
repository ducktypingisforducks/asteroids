import pygame
from circleshape import CircleShape
from shot import Shot
from constants import *

class Player(CircleShape):
    def __init__(self, x, y, cooldown_timer=0):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.angular_speed = PLAYER_TURN_SPEED
        self.cooldown_timer = cooldown_timer

    @property
    def forward(self):
        return pygame.Vector2(0, 1).rotate(self.rotation)

    @property
    def right(self):
        return pygame.Vector2(1, 0).rotate(self.rotation)

    def triangle(self):
        forward = self.forward * self.radius
        right = self.right * self.radius / 1.5
        a = self.position + forward
        b = self.position - forward - right
        c = self.position - forward + right
        return [a, b, c]

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)
    
    def rotate(self, dt):
        self.rotation += self.angular_speed * dt

    def move(self, dt):
        self.position += self.forward * PLAYER_SPEED * dt

    def update(self, dt):
        keys = pygame.key.get_pressed()
        self.cooldown_timer -= dt

        if keys[pygame.K_a]:
            self.rotate(-dt)

        if keys[pygame.K_d]:
            self.rotate(dt)

        if keys[pygame.K_w]:
            self.move(dt)

        if keys[pygame.K_s]:
            self.move(-dt)

        if keys[pygame.K_SPACE]:
            if self.cooldown_timer <= 0:
                self.shoot()
                self.cooldown_timer = PLAYER_SHOOT_COOLDOWN_SECONDS

    def shoot(self):
        shot = Shot(self.position.x, self.position.y)
        shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED

