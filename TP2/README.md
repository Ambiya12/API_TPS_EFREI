# TP2 — Scripter avec une API REST

Les scripts interrogent JSONPlaceholder avec Python 3.10 ou plus récent. Placez-vous dans `TPS/TP2` avant de lancer les commandes.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python ex1.py
```

| Script | Résultat |
| --- | --- |
| `ex1.py` | Fiche de l'utilisateur 1 et liste des utilisateurs. La réponse JSON de `/users/1` devient un `dict` en Python. |
| `ex2.py` | Filtrage des tâches, comparaison des taux et des durées, puis articles 11 à 20. |
| `ex3.py` | Auteur et commentaires d'un article, auteurs les plus commentés et domaines des adresses e-mail. |
| `ex4.py` | Réponses aux écritures simulées et vérification de l'en-tête JSON envoyé. |
| `ex5.py` | Réponse `404`, utilisateur absent, erreurs réseau et nouvelles tentatives. |
| `ex6.py` | Génération de `rapport.csv` et `rapport.json` dans le répertoire courant. `python rapport.py` lance le même rapport. |

## Exercice 2 — Comparaison des durées

La première méthode paie la latence réseau à chaque requête filtrée, une fois par utilisateur. La seconde reçoit toutes les tâches en un seul appel, puis calcule les mêmes taux en Python, ce qui réduit généralement le temps total. Le script affiche les durées mesurées à chaque exécution.

## Exercice 4 — Client du blog

```bash
python blog.py lire 5
python blog.py creer "Titre" "Contenu"
python blog.py modifier 5 "Nouveau titre"
python blog.py supprimer 5
```

`POST` répond normalement `201 Created`, le code prévu pour la création d'une ressource. Un `PUT` avec le titre seul remplace les champs modifiables de l'article et fait disparaître `body` et `userId` de la réponse. `PATCH` conserve ces champs. Les écritures sont simulées par JSONPlaceholder.

## Exercice 5 — Tableau des erreurs

| Situation | Exception ou code | Réaction du script |
| --- | --- | --- |
| Ressource introuvable | HTTP `404`, JSON `{}`, puis `HTTPError` avec `raise_for_status()` | `get_user()` affiche un message et renvoie `None`. `appel_api()` transmet l'erreur dès le premier appel. |
| Serveur injoignable | `requests.exceptions.ConnectionError` | `appel_api()` réessaie si le nombre de tentatives le permet. L'exercice affiche un message si le serveur reste injoignable. |
| Réponse trop lente | `requests.exceptions.Timeout` | Les appels utilisent `timeout=2`. `appel_api()` peut réessayer et l'exercice affiche un message si le délai est encore dépassé. |
| Erreur serveur | HTTP `5xx`, puis `HTTPError` | `appel_api()` réessaie puis transmet la dernière erreur si elle persiste. |

`tentatives=3` compte le premier appel. Les deux pauses sont de 1 et 2 secondes. Avec quatre tentatives, la troisième pause dure 4 secondes.

## Exercice 6 — Rapport d'activité

Le rapport utilise cinq requêtes, une par collection. L'utilisateur le plus actif est celui qui a reçu le plus de commentaires. En cas d'égalité, le plus petit identifiant apparaît en premier. La moyenne affichée est la moyenne des taux par utilisateur.

Les deux exemples de rapport ont été générés avec les données publiées dans le [dépôt de JSONPlaceholder](https://github.com/typicode/jsonplaceholder/blob/master/data.json).
