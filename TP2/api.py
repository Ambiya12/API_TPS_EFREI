"""Appels HTTP et gestion des erreurs pour JSONPlaceholder."""

import time

import requests


BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 2


def appel_api(url, tentatives=3):
    """Effectue un GET et relance les erreurs réseau et serveur temporaires."""
    if tentatives < 1:
        raise ValueError("Il faut au moins une tentative.")

    for essai in range(tentatives):
        try:
            reponse = requests.get(url, timeout=TIMEOUT)
            reponse.raise_for_status()
            return reponse
        except requests.exceptions.HTTPError as erreur:
            if not 500 <= erreur.response.status_code < 600 or essai == tentatives - 1:
                raise
        except (requests.exceptions.ConnectionError, requests.exceptions.Timeout):
            if essai == tentatives - 1:
                raise

        # Attendre uniquement s'il reste un nouvel essai à faire.
        time.sleep(2**essai)
