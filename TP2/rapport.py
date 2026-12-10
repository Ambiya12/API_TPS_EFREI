"""Génère un rapport CSV et JSON à partir des collections de JSONPlaceholder."""

import csv
import json
import sys
from collections import Counter
from pathlib import Path
from statistics import mean

import requests

from api import BASE_URL, appel_api


ROUTES = ("users", "posts", "comments", "todos", "albums")
COLONNES = (
    "id", "nom", "ville", "articles", "commentaires_recus", "taches", "taux_termine", "albums"
)


def construire_rapport(donnees):
    auteur_par_article = {article["id"]: article["userId"] for article in donnees["posts"]}
    articles = Counter(auteur_par_article.values())
    commentaires_recus = Counter(
        auteur_par_article[commentaire["postId"]] for commentaire in donnees["comments"]
    )
    taches = Counter(tache["userId"] for tache in donnees["todos"])
    terminees = Counter(tache["userId"] for tache in donnees["todos"] if tache["completed"])
    albums = Counter(album["userId"] for album in donnees["albums"])

    rapport = []
    for utilisateur in donnees["users"]:
        identifiant = utilisateur["id"]
        total_taches = taches[identifiant]
        taux = 100 * terminees[identifiant] / total_taches if total_taches else 0.0
        rapport.append({
            "id": identifiant,
            "nom": utilisateur["name"],
            "ville": utilisateur["address"]["city"],
            "articles": articles[identifiant],
            "commentaires_recus": commentaires_recus[identifiant],
            "taches": total_taches,
            "taux_termine": taux,
            "albums": albums[identifiant],
        })

    return sorted(rapport, key=lambda ligne: (-ligne["commentaires_recus"], ligne["id"]))


def exporter(rapport):
    with Path("rapport.csv").open("w", encoding="utf-8", newline="") as fichier:
        ecrivain = csv.DictWriter(fichier, fieldnames=COLONNES, lineterminator="\n")
        ecrivain.writeheader()
        ecrivain.writerows(rapport)

    with Path("rapport.json").open("w", encoding="utf-8") as fichier:
        json.dump(rapport, fichier, indent=2, ensure_ascii=False)
        fichier.write("\n")


def main():
    try:
        # Le rapport limite chaque route à un seul appel pour respecter le budget HTTP.
        donnees = {route: appel_api(f"{BASE_URL}/{route}", tentatives=1).json() for route in ROUTES}
    except requests.exceptions.RequestException as erreur:
        print(f"Impossible de récupérer les données de l'API : {erreur}", file=sys.stderr)
        return 1

    rapport = construire_rapport(donnees)
    exporter(rapport)

    if rapport:
        premier = rapport[0]
        moyenne = mean(ligne["taux_termine"] for ligne in rapport)
        print(
            f"Utilisateur le plus actif : {premier['nom']} "
            f"({premier['commentaires_recus']} commentaires reçus)"
        )
        print(f"Taux moyen de tâches terminées : {moyenne:.1f} %")
    else:
        print("Aucun utilisateur à inclure dans le rapport.")
    print(f"Nombre de requêtes HTTP : {len(donnees)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
