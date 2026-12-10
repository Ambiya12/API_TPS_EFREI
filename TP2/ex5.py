"""Exercice 5 — Examiner un 404 et gérer les erreurs HTTP et réseau."""

import sys

import requests

from api import BASE_URL, TIMEOUT, appel_api
from ex1 import get_user


def main():
    url_absente = f"{BASE_URL}/users/999"
    try:
        reponse = requests.get(url_absente, timeout=TIMEOUT)
        print(f"GET /users/999 : HTTP {reponse.status_code}, JSON : {reponse.json()}")
        print(f"Résultat de get_user(999) : {get_user(999)}")

        try:
            appel_api(url_absente)
        except requests.exceptions.HTTPError as erreur:
            if erreur.response.status_code != 404:
                raise
            print("Le 404 est transmis dès la première tentative.")

        try:
            appel_api("https://jsonplaceholder.invalid")
        except requests.exceptions.ConnectionError:
            print("Serveur injoignable après les tentatives de connexion.")
    except requests.exceptions.Timeout:
        print(f"Réponse trop lente : délai de {TIMEOUT} secondes dépassé.", file=sys.stderr)
        return 1
    except requests.exceptions.RequestException as erreur:
        print(f"Impossible de terminer l'exercice : {erreur}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
