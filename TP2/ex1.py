"""Exercice 1 — Lire un utilisateur et afficher la collection."""

import requests

from api import BASE_URL, TIMEOUT


def get_user(user_id):
    """Renvoie le dictionnaire d'un utilisateur, ou None pour un 404 (exercice 5)."""
    try:
        reponse = requests.get(f"{BASE_URL}/users/{user_id}", timeout=TIMEOUT)
        reponse.raise_for_status()
    except requests.exceptions.HTTPError as erreur:
        if erreur.response.status_code == 404:
            print(f"Utilisateur {user_id} introuvable.")
            return None
        raise

    return reponse.json()


def main():
    utilisateur = get_user(1)
    if utilisateur is not None:
        print(f"Type Python : {type(utilisateur).__name__}")
        print(f"Nom : {utilisateur['name']}")
        print(f"E-mail : {utilisateur['email']}")
        print(f"Ville : {utilisateur['address']['city']}")

    reponse = requests.get(f"{BASE_URL}/users", timeout=TIMEOUT)
    reponse.raise_for_status()
    print(f"\nGET /users : HTTP {reponse.status_code}")
    for utilisateur in reponse.json():
        print(f"[{utilisateur['id']}] {utilisateur['name']} - {utilisateur['company']['name']}")


if __name__ == "__main__":
    main()
