import pygame
from reglages import *
from elements import Joueur


class Jeu:

    def __init__(self) -> None:
        pygame.init()

        self.ecran: pygame.Surface = pygame.display.set_mode(
            (LARGEUR, HAUTEUR)
        )

        pygame.display.set_caption("Mon jeu")

        self.horloge: pygame.time.Clock = pygame.time.Clock()
        self.joueur: Joueur = Joueur(100, 450)
        self.en_cours: bool = True

    def gerer_evenements(self) -> None:
        for evenement in pygame.event.get():
            if evenement.type == pygame.QUIT:
                self.en_cours = False

    def update(self) -> None:
        touches: pygame.key.ScancodeWrapper = pygame.key.get_pressed()
        self.joueur.update(touches)

    def dessiner(self) -> None:

        # Fond
        self.ecran.fill(BLEU)

        # Mur sur toute la largeur
        pygame.draw.rect(
            self.ecran,
            NOIR,
            (0, SOL - MUR_HAUTEUR, LARGEUR, MUR_HAUTEUR)
        )

        # Sol
        pygame.draw.rect(
            self.ecran,
            VERT,
            (0, SOL, LARGEUR, HAUTEUR - SOL)
        )

        # Joueur
        self.joueur.dessiner(self.ecran)

        pygame.display.flip()

    def lancer(self) -> None:
        while self.en_cours:

            self.gerer_evenements()
            self.update()
            self.dessiner()

            self.horloge.tick(FPS)

        pygame.quit()


if __name__ == "__main__":
    jeu: Jeu = Jeu()
    jeu.lancer()