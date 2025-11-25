class Utilisateur:
    def __init__(self, username, email, password):
        self.username = username
        self.email = email
        self.password = password

    def se_connecter(self):
        if len(self.password) > 8:
            print(f"M {self.username}, vous êtes connecté sur le compte {self.email}.")
        else:
            print("Mot de passe trop court pour se connecter.")

utilisateur = Utilisateur("JohnDoe", "john@example.com", "password123")
utilisateur.se_connecter()
