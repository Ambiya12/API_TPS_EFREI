"""Exercice 2 — Filtrer, mesurer deux méthodes et paginer des résultats."""

from collections import defaultdict
from time import perf_counter

import requests

from api import BASE_URL, TIMEOUT


def demander(route, **params):
    reponse = requests.get(f"{BASE_URL}{route}", params=params, timeout=TIMEOUT)
    reponse.raise_for_status()
    return reponse


def taux_termine(taches):
    return 100 * sum(tache["completed"] for tache in taches) / len(taches) if taches else 0.0


def main():
    exemple = demander("/todos", userId=3, completed="true")
    print(f"URL appelée : {exemple.url}")

    taches = demander("/todos", userId=5).json()
    terminees = sum(tache["completed"] for tache in taches)
    print(f"Utilisateur 5 : {terminees} terminées, {len(taches) - terminees} non terminées")

    utilisateurs = demander("/users").json()
    identifiants = [utilisateur["id"] for utilisateur in utilisateurs]

    # Les deux mesures incluent les appels HTTP et le calcul des taux.
    debut = perf_counter()
    taux_filtres = {
        identifiant: taux_termine(demander("/todos", userId=identifiant).json())
        for identifiant in identifiants
    }
    duree_filtres = perf_counter() - debut

    debut = perf_counter()
    par_utilisateur = defaultdict(list)
    for tache in demander("/todos").json():
        par_utilisateur[tache["userId"]].append(tache)
    taux_groupes = {
        identifiant: taux_termine(par_utilisateur[identifiant]) for identifiant in identifiants
    }
    duree_groupement = perf_counter() - debut

    print("\nUtilisateur | Appels filtrés | Regroupement Python")
    for identifiant in identifiants:
        taux_filtre = taux_filtres[identifiant]
        taux_groupe = taux_groupes[identifiant]
        print(f"{identifiant:11} | {taux_filtre:12.1f} % | {taux_groupe:17.1f} %")
    print(f"\n{len(identifiants)} requêtes filtrées : {duree_filtres:.4f} s")
    print(f"Une requête et regroupement : {duree_groupement:.4f} s")

    print("\nArticles 11 à 20")
    for article in demander("/posts", _page=2, _limit=10).json():
        print(f"[{article['id']}] {article['title']}")


if __name__ == "__main__":
    main()
