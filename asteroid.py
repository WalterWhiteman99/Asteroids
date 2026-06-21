import pygame
from circleshape import CircleShape
from constants import LINE_WIDTH
from constants import ASTEROID_MIN_RADIUS
import random
from logger import log_event
class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    def update(self, dt):
        self.position += (self.velocity * dt)
    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            anglo_saxon = random.uniform(20, 50)
            vac_1 = self.velocity.rotate(anglo_saxon)
            vac_2 = self.velocity.rotate(-anglo_saxon)
            new_radi = self.radius - ASTEROID_MIN_RADIUS
            Asteroid1 = Asteroid(self.position.x, self.position.y, new_radi)
            Asteroid1.velocity = vac_1 * 1.2
            Asteroid2 = Asteroid(self.position.x, self.position.y, new_radi)
            Asteroid2.velocity = vac_2 * 1.2