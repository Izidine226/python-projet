from voiture import Voiture

class Place:

    def __init__(self, identifiant: str, niveau: int, longueur: float, hauteur: float):
        self.identifiant = identifiant
        self.niveau = niveau
        self.longueur = longueur
        self.hauteur = hauteur
        self.est_libre = True
        self.voiture_actuelle = None  # Type: Voiture ou None

    def affecter_voiture(self, voiture: Voiture) -> bool:
       
        pass

    def liberer(self):
       
        pass