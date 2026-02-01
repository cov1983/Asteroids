import pygame
import random
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        # Logic to create smaller asteroids would go here
        if self.radius <= ASTEROID_MIN_RADIUS:
            return []
        
        log_event("asteroid_split")
        
        # Create two smaller asteroids
        new_angle = random.uniform(20, 50)
        asteroid1_direction = self.velocity.rotate(new_angle)
        asteroid2_direction = self.velocity.rotate(-new_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid1.velocity = asteroid1_direction * 1.2
        asteroid2.velocity = asteroid2_direction * 1.2
        
        return [asteroid1, asteroid2]