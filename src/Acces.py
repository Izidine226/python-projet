from camera import Camera
from BorneTicket import BorneTicket
from Teleporteur import Teleporteur

class Acces:
   
    def __init__(self, id_acces: int):
        self.id_acces = id_acces
        self.camera = Camera()
        self.borne = BorneTicket()
    
        self.teleporteurs = [Teleporteur(), Teleporteur()] 
    
    def entrer_voiture(self):
      
        pass