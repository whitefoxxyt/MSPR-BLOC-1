# Omniretail Connect — environnement MSPR Bloc 3

Environnement pédagogique minimal destiné aux preuves de surveillance, contrôle, qualité de données et continuité.

## Prérequis
- Docker Engine ou Docker Desktop
- Docker Compose v2
- Python 3 pour activer les scénarios
- 4 vCPU / 8 Go de RAM minimum pour le package seul

## Démarrage
```bash
docker compose up -d --build
python3 docs/verification_technique.py
```

- API : http://localhost:8000
- Liveness : http://localhost:8000/health
- Readiness PostgreSQL : http://localhost:8000/ready
- Documentation API : http://localhost:8000/docs
- Interface : http://localhost:8080

PostgreSQL n'est pas exposé sur le port 5432 de l'hôte. Il reste accessible aux services du projet via le réseau Docker interne.

## Cohérence avec l’annexe A8 V2
L’environnement technique utilise volontairement un sous-ensemble réduit du jeu analytique A8 V2. Il partage plusieurs références afin de permettre des rapprochements entre l’analyse de données et les démonstrations techniques, sans reproduire les 2 050 lignes du classeur.

Repères communs notamment conservés :
- clients `C-1001`, `C-1044` et `C-1010` ;
- produits `OC-88421`, `OC-88436`, `OC-77102`, `OC-55218`, `OC-33008` et `OC-91200` ;
- commandes `O-260801-001` et `O-260802-003` ;
- situation de disponibilité de `OC-88421`, utilisée par le scénario de retard de synchronisation.

Le classeur A8 V2 est destiné au profilage, aux contrôles qualité et aux travaux data. Le package Docker reste un environnement réduit destiné aux preuves techniques. Les deux ressources sont cohérentes, mais ne doivent pas être considérées comme deux copies exhaustives d’une même base.

## Scénarios de test disponibles
Le répertoire `scenarios/` contient plusieurs scripts permettant de provoquer ou de modifier temporairement certains comportements de l’environnement.

Les scripts peuvent être inspectés avant utilisation. Leur choix, leur combinaison et l’interprétation des résultats relèvent de l’équipe.

Pour revenir à l’état de base après l’utilisation des scénarios S1 à S4 :
```bash
python3 scenarios/reset_scenarios.py
```

Après un arrêt volontaire de la base, le service peut être redémarré avec les commandes Docker usuelles.

## Réinitialisation de l’environnement
Les données initiales sont disponibles dans `data/seed.sql` et `data/backup_initial.sql`. Le fichier `docker-compose.yml` permet de recréer l’environnement de départ.

Le package ne fournit volontairement pas de procédure de continuité ou de reprise prête à l’emploi.

## Principe pédagogique
Aucun SIEM, outil de supervision ou PRA complet n'est préinstallé. L'équipe sélectionne, met en œuvre et justifie les dispositifs utiles à sa réponse.
