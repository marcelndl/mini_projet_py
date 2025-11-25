class livre:
     def __init__(self, titre, auteur):
        self.titre = titre
        self.auteur = auteur
        self.disponible = True
     
     def __str__(self):
         return f"'{self.titre}' par {self.auteur} - {'Disponible' if self.disponible else 'Emprunté'}"

class librairy: 
    def __init__(self):
        self.__init = []
        
    def ajouter_livre(self, livre):
        self.__init.append(livre)

    def prêt_livre(self, livre):
        if livre in self.__init and livre.disponible:
            livre.disponible = False
            return f"Le livre {livre.titre} a été emprunté avec succès."
        else:
            return f"Le livre {livre.titre} n'est pas disponible pour le prêt."                                         
 