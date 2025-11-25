class Utilisateur:
    def __init__(self,username,email,password):
        self.username = username        
        self.email = email
        self.password = password

    def se_connecter(self):
        if len(self.password) >= 8:
            return f"{self.username} s'est connecté avec succès." 
        else:
            return "Échec de la connexion : mot de passe incorrecte"
        
class etudiant(Utilisateur):
    def __init__(self,username,email,password,matricule):
        super().__init__(username,email,password)
        self.matricule = matricule

U1 = Utilisateur("marcel", "ndlemarcel@gmail.com", "marcel1234")
U1.se_connecter()

U2 = Utilisateur("alice", "alice@gmail.com", "alice2")
U2.se_connecter()

U3 = Utilisateur("bob", "bob@gmail.com", "bob3")
U3.se_connecter()