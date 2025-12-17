class Client:
    
    def __init__(self, nom: str, prenom: str):
        self.nom = nom
        self.prenom = prenom
        self.voiture = None 
    
    def est_abonne(self) -> bool:
        """
        Indique si le client possède un abonnement actif.
        """
        return False 

class Abonne(Client):
    """
    Un client qui possède un abonnement et des services supplémentaires.
    """
    def __init__(self, nom: str, prenom: str, num_abonnement: str):
        super().__init__(nom, prenom)
        self.num_abonnement = num_abonnement
    
    def est_abonne(self) -> bool:
        return True

    def demander_service(self, type_service: str):
       
        pass