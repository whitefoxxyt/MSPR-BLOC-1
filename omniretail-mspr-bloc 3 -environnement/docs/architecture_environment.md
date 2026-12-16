# Architecture de l’environnement pédagogique

```text
Navigateur :8080
      |
      v
 FRONT-DEMO (nginx) ----HTTP----> OMNI-API :8000 ----SQL----> OMNI-DB (PostgreSQL)
                                  |
                                  +---- logs ----> ./logs/api.log

 SYNC-WORKER -------------------------- logs ----> ./logs/worker.log
      |
      +---- lit les indicateurs de scénario dans ./shared

 Scripts S1-S4 -> ./shared/*.flag
 Script S5 -> docker compose stop db
```

L’environnement ne constitue pas une architecture cible. Les équipes restent libres d’ajouter supervision, collecte de logs, alertes, contrôles ou mécanismes de reprise.
