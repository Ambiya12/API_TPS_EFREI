"""Exercice 3 — Relier les utilisateurs, les articles et les commentaires."""

from collections import Counter
from functools import cache

from api import BASE_URL, appel_api


@cache
def charger_donnees():
    # Trois requêtes en cas de succès, une par collection. Le cache sert à toutes les questions.
    utilisateurs = appel_api(f"{BASE_URL}/users", tentatives=1).json()
    articles = appel_api(f"{BASE_URL}/posts", tentatives=1).json()
    commentaires = appel_api(f"{BASE_URL}/comments", tentatives=1).json()
    return (
        {utilisateur["id"]: utilisateur for utilisateur in utilisateurs},
        {article["id"]: article for article in articles},
        commentaires,
    )


def afficher_article(post_id):
    utilisateurs, articles, commentaires = charger_donnees()
    article = articles.get(post_id)
    if article is None:
        print(f"Article {post_id} introuvable.")
        return

    auteur = utilisateurs[article["userId"]]
    nombre = sum(commentaire["postId"] == post_id for commentaire in commentaires)
    print(f"Titre : {article['title']}")
    print(f"Auteur : {auteur['name']}")
    print(f"Commentaires : {nombre}")


def main():
    afficher_article(1)
    utilisateurs, articles, commentaires = charger_donnees()
    commentaires_recus = Counter(
        articles[commentaire["postId"]]["userId"] for commentaire in commentaires
    )
    maximum = max(commentaires_recus.values(), default=0)
    premiers = [user_id for user_id in sorted(utilisateurs) if commentaires_recus[user_id] == maximum]
    if premiers:
        print(f"\nAuteur le plus commenté : {utilisateurs[premiers[0]]['name']} ({maximum})")
        if len(premiers) > 1:
            noms_ex_aequo = [utilisateurs[user_id]["name"] for user_id in premiers[1:]]
            print("Auteurs ex æquo : " + ", ".join(noms_ex_aequo))

    domaines = {
        commentaire["email"].rsplit("@", 1)[1].lower()
        for commentaire in commentaires
        if articles[commentaire["postId"]]["userId"] == 1
    }
    print("\nDomaines des e-mails des personnes ayant commenté les articles de l'utilisateur 1")
    for domaine in sorted(domaines):
        print(domaine)


if __name__ == "__main__":
    main()
