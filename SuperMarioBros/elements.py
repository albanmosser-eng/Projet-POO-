import pygame
from reglages import *


class Joueur:

    def __init__(self, x: int, y: int) -> None:
        self.rect: pygame.Rect = pygame.Rect(x, y, 40, 50)
        self.vitesse_y: float = 0.0
        self.au_sol: bool = True

    def update(self, touches: pygame.key.ScancodeWrapper) -> None:

        # Vitesse normale ou course
        vitesse: int = VITESSE

        if touches[pygame.K_LSHIFT] or touches[pygame.K_RSHIFT]:
            vitesse = VITESSE_COURSE

        # Déplacement gauche et droite
        if touches[pygame.K_RIGHT]:
            self.rect.x += vitesse

        if touches[pygame.K_LEFT]:
            self.rect.x -= vitesse

        # Limites de l'écran
        if self.rect.left < 0:
            self.rect.left = 0

        if self.rect.right > LARGEUR:
            self.rect.right = LARGEUR

        # Saut
        if touches[pygame.K_SPACE] and self.au_sol:
            self.vitesse_y = SAUT
            self.au_sol = False

        # Gravité
        self.vitesse_y += GRAVITE
        self.rect.y += round(self.vitesse_y)

        # Collision avec le sol
        if self.rect.bottom >= SOL:
            self.rect.bottom = SOL
            self.vitesse_y = 0
            self.au_sol = True

    def dessiner(self, ecran: pygame.Surface) -> None:
        pygame.draw.rect(ecran, ROUGE, self.rect)