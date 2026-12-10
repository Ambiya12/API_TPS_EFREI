"""Exercice 4 — Observer les réponses à POST, PUT, PATCH et DELETE."""

from blog import requete_article


def main():
    nouvel_article = {"title": "Mon titre", "body": "Mon contenu", "userId": 1}
    creation = requete_article("POST", donnees=nouvel_article)
    print(f"POST : HTTP {creation.status_code}, ID attribué : {creation.json()['id']}")
    print("Le code 201 indique que le serveur a créé une ressource.")
    print(f"Content-Type envoyé : {creation.request.headers['Content-Type']}")

    remplacement = requete_article("PUT", 1, nouvel_article)
    print(f"\nPUT complet : {remplacement.json()}")

    # Comparer les deux méthodes avec le même corps limité au titre.
    titre = {"title": "Nouveau titre"}
    put = requete_article("PUT", 1, titre).json()
    patch = requete_article("PATCH", 1, titre).json()
    print(f"PUT avec le titre seul : {put}")
    print(f"PATCH avec le titre seul : {patch}")
    champs_disparus = sorted(patch.keys() - put.keys())
    print(f"Champs présents dans PATCH et absents de PUT : {', '.join(champs_disparus)}")

    suppression = requete_article("DELETE", 1)
    print(f"\nDELETE : HTTP {suppression.status_code}")
    print(f"Corps de la réponse : {suppression.text}")


if __name__ == "__main__":
    main()
