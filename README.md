# mini-siem

Un mini-SIEM écrit en Python, développé pas à pas dans le cadre de mon M1 Cybersécurité.

L'objectif est de reproduire la chaîne de base d'un SIEM : collecter des logs, les normaliser, les stocker, puis détecter des comportements suspects avec des règles mappées sur MITRE ATT&CK.

> 🚧 Projet en cours de développement. Seule la première brique (le parsing des logs SSH) est commencée.

## Fonctionnement prévu

```
logs (auth.log, nginx…) → parsing → stockage SQLite → règles de détection → alertes
```

1. **Collecte** : lecture de `/var/log/auth.log`, puis des logs nginx
2. **Parsing** : chaque ligne devient un événement normalisé (timestamp, host, action, user, IP)
3. **Stockage** : base SQLite
4. **Détection** : règles en YAML (seuil + fenêtre de temps + regroupement par IP), mappées sur MITRE ATT&CK
5. **Alertes** : console, puis Discord ou e-mail
6. **Dashboard** : interface web avec FastAPI

## État actuel

Le parser (`parser.py`) analyse une ligne de log `sshd` et :

- extrait le **nom d'utilisateur** et l'**adresse IP** source ;
- gère les tentatives sur des comptes inexistants (`Failed password for invalid user …`) ;
- ignore sans planter les lignes qui ne concernent pas une connexion ;
- distingue une connexion **échouée** (`Failed`) d'une connexion **réussie** (`Accepted`).

## Lancer le projet

Prérequis : Python 3.11 ou plus récent.

```bash
python parser.py
```

Pour l'instant, la ligne analysée est écrite directement dans `parser.py`.

## Feuille de route

- [ ] Fonction `parse_line()` pour les lignes sshd (Failed / Accepted password, invalid user)
- [ ] Stockage SQLite des événements
- [ ] Règle brute-force SSH : 5 échecs en 60 s depuis la même IP ([T1110](https://attack.mitre.org/techniques/T1110/))
- [ ] Alertes console et commandes CLI (`ingest`, `detect`, `watch`)
- [ ] Tests pytest et intégration continue avec GitHub Actions
- [ ] Corrélation (connexion réussie après plusieurs échecs), dashboard, lab Docker d'attaque, parser nginx

## Stack

Python 3.11+ (bibliothèque standard autant que possible), PyYAML, SQLite, pytest, puis FastAPI et Docker Compose.
