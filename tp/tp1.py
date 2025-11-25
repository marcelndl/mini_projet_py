class Film:
    def __init__(self, titre, duree, genre):
        self.titre = titre
        self.duree = duree
        self.genre = genre

    def __str__(self):
        return f"Titre: {self.titre}, Durée: {self.duree} min, Genre: {self.genre}"


class Catalogue:
    def __init__(self):
        self.films = []

    def ajouter_film(self, film):
        self.films.append(film)
        print(f"Le film '{film.titre}' a été ajouté au catalogue.")

    def rechercher_par_genre(self, genre):
        films_trouves = [film for film in self.films if film.genre.lower() == genre.lower()]
        if films_trouves:
            print(f"\nFilms trouvés dans le genre '{genre}':")
            for film in films_trouves:
                print(film)
        else:
            print(f"\nAucun film trouvé dans le genre '{genre}'.")
        return films_trouves

    def afficher_tous_les_films(self):
        if self.films:
            print("\n--- Tous les films du catalogue ---")
            for film in self.films:
                print(film)
            print("----------------------------------")
        else:
            print("\nLe catalogue est vide.")

if __name__ == "__main__":
    catalogue_cinema = Catalogue()

    film1 = Film("Inception", 148, "Science-fiction")
    film2 = Film("Le Parrain", 175, "Drame")
    film3 = Film("Interstellar", 169, "Science-fiction")
    film4 = Film("La La Land", 128, "Musical")

    catalogue_cinema.ajouter_film(film1)
    catalogue_cinema.ajouter_film(film2)
    catalogue_cinema.ajouter_film(film3)
    catalogue_cinema.ajouter_film(film4)

    catalogue_cinema.afficher_tous_les_films()

    catalogue_cinema.rechercher_par_genre("Science-fiction")
    catalogue_cinema.rechercher_par_genre("Drame")
    catalogue_cinema.rechercher_par_genre("Comédie")

    catalogue_cinema.afficher_tous_les_films()