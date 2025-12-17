from place import Place
from voiture import Voiture

class Parking:
   
    def __init__(self):
        self.places = [] # Liste d'objets Place
        self.acces = []  # Liste d'objets Acces
    
    def ajouter_place(self, place: Place):
        
        pass

    def rechercher_place_disponible(self, voiture: Voiture) -> Place:
       
        pass
    
    def place_est_libre(self, id_place: str) -> bool:
        
        pass