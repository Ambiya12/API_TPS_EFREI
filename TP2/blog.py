"""Client en ligne de commande pour les articles de JSONPlaceholder."""

import argparse
import json
import sys

import requests

from api import BASE_URL, TIMEOUT


EN_TETES_JSON = {"Content-Type": "application/json; charset=UTF-8"}


def requete_article(methode, post_id=None, donnees=None):
    url = f"{BASE_URL}/posts"
    if post_id is not None:
        url = f"{url}/{post_id}"

    options = {"timeout": TIMEOUT}
    if donnees is not None:
        options.update(json=donnees, headers=EN_TETES_JSON)

    reponse = requests.request(methode, url, **options)
    reponse.raise_for_status()
    return reponse


def main():
    parseur = argparse.ArgumentParser(description="Lire et modifier les articles du blog.")
    commandes = parseur.add_subparsers(dest="commande", required=True)
    commandes.add_parser("lire", help="Lire un article").add_argument("id", type=int)
    creation = commandes.add_parser("creer", help="Créer un article")
    creation.add_argument("titre")
    creation.add_argument("contenu")
    modification = commandes.add_parser("modifier", help="Modifier le titre d'un article")
    modification.add_argument("id", type=int)
    modification.add_argument("titre")
    commandes.add_parser("supprimer", help="Supprimer un article").add_argument("id", type=int)
    args = parseur.parse_args()

    try:
        if args.commande == "lire":
            reponse = requete_article("GET", args.id)
        elif args.commande == "creer":
            reponse = requete_article(
                "POST", donnees={"title": args.titre, "body": args.contenu, "userId": 1}
            )
        elif args.commande == "modifier":
            reponse = requete_article("PATCH", args.id, {"title": args.titre})
        else:
            reponse = requete_article("DELETE", args.id)

        print(f"HTTP {reponse.status_code}")
        if reponse.content:
            print(json.dumps(reponse.json(), indent=2, ensure_ascii=False))
    except requests.exceptions.RequestException as erreur:
        print(f"Impossible d'exécuter la commande : {erreur}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
