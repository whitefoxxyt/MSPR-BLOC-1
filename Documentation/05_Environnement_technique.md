# 05 — Environnement technique (A12 + package Docker)

Dossier : `omniretail-mspr-bloc 3 -environnement/`

## 1. Architecture fournie

```
Navigateur :8080
      │
      ▼
 FRONT-DEMO (nginx:alpine) ──HTTP──► OMNI-API :8000 (FastAPI/Python 3.12) ──SQL──► OMNI-DB (postgres:16-alpine)
                                          │                                          ▲  (non exposé sur l'hôte)
                                          └── logs ──► ./logs/api.log                │
 SYNC-WORKER (Python) ─── toutes les 15 s : SELECT 1 ────────────────────────────────┘
      │  └── logs ──► ./logs/worker.log
      └── lit les drapeaux ./shared/*.flag

 Scénarios S1–S4 → créent ./shared/xxx.flag     Scénario S5 → docker compose stop db
```

| Service | Image | Port | Rôle |
|---------|-------|------|------|
| `db` | postgres:16-alpine | interne 5432 | Base `omniretail`, initialisée par `data/seed.sql` |
| `api` | build `./api` | **8000** | Endpoints produits, stocks, commandes, SAV, health, ready |
| `worker` | build `./worker` | – | Simule la synchronisation stock → disponibilité (log toutes les 15 s) |
| `frontend` | nginx:alpine | **8080** | Page HTML minimale |

## 2. Démarrage

```bash
cd "omniretail-mspr-bloc 3 -environnement"
docker compose up -d --build
python docs/verification_technique.py      # vérifie health, ready, products, stock, frontend
```
- API : http://localhost:8000, documentation Swagger : http://localhost:8000/docs
- Front : http://localhost:8080
- Logs : `docker compose logs -f api worker`, ou les fichiers `logs/api.log` et `logs/worker.log`
- Prérequis : Docker Desktop + Compose v2, Python 3, 4 cœurs, 8 Go de RAM, 15 Go de disque

> **Chaque membre doit lancer l'environnement dès la première séance** pour isoler les problèmes d'installation (le sujet le recommande).

## 3. Endpoints

| Méthode | Route | Comportement | À noter |
|---------|-------|--------------|---------|
| GET | `/health` | Toujours `OK` si le processus répond | **Liveness** : reste OK même si la base est arrêtée |
| GET | `/ready` | `SELECT 1` sur PostgreSQL, sinon **503** | **Readiness** : le bon indicateur de disponibilité réelle |
| GET | `/products`, `/products/{sku}` | Catalogue | |
| GET | `/stocks/{sku}` | Stock physique, réservé, disponible | Affecté par S1 et S3 |
| GET | `/orders/{id}` | Lecture d'une commande | Affecté par S3 |
| POST | `/orders` | Crée une commande `CONFIRMED` si stock visible ≥ quantité, sinon `REJECTED` | Affecté par S1 et S4 |
| GET | `/sav/{case_id}` | Lecture d'un ticket SAV | Affecté par S4 |

## 4. Les 5 scénarios et leur lien avec les incidents réels

| Scénario | Script | Effet technique | Incident A7 reproduit | Ce qu'on peut démontrer |
|----------|--------|-----------------|------------------------|-------------------------|
| **S1** stock delay | `scenario_s1_stock_delay.py` | `/stocks/OC-88421` renvoie `available_stock=31` au lieu de 26 ; log `WARNING stale availability … source_age=00:18:03` ; une commande de 27 à 31 unités est **CONFIRMED** à tort ; worker en `COMPLETED_WITH_WARNINGS` | **INC-0217** (même SKU, même âge 00:18:03) ; A8 ligne ECOM_VIEW 31 contre WMS 26 | Contrôle de cohérence stock, alerte de fraîcheur, impact métier (commande acceptée sans stock) |
| **S2** partial failure | `scenario_s2_partial_failure.py` | Worker : `ERROR … status=PARTIAL_FAILURE rejected=27 processed=1842 retry_policy=NONE` toutes les 15 s | **INC-0217** (log identique), proche de **INC-0726** | Alerte sur motif de log, distinction « terminé » / « réussi » |
| **S3** latency | `scenario_s3_latency.py` | `/stocks` et `/orders/{id}` répondent en **4,5 s** ; `/health` reste rapide et OK | **INC-0311** (healthcheck UP pendant la lenteur) | Sonde de temps de réponse métier (SLO), p95, alerte |
| **S4** verbose logs | `scenario_s4_verbose_logs.py` | Logs avec `customer_email="…"` et le payload complet sur `/orders` et `/sav` | **INC-0614** (même email `lea.martin@example.test`) | **Contrôle automatisé de conformité** : détection de PII dans les logs (regex email / téléphone), masquage |
| **S5** database stop | `scenario_s5_database_stop.py` | `docker compose stop db` : `/ready` en **503**, `/health` toujours OK, worker `DB_UNAVAILABLE` | Scénarios A10 (indisponibilité) | **Test de continuité** : détection, redémarrage, mesure du RTO, cohérence des données |

**Remise à zéro :**
```bash
python scenarios/reset_scenarios.py     # supprime les drapeaux S1–S4
docker compose start db                 # après S5
docker compose down -v                  # supprime aussi le volume (retour aux données initiales)
```

## 5. Faiblesses observées dans le package (matière pour le diagnostic et les preuves)

> Attention : le package est volontairement minimal et n'est pas « l'architecture cible ». Ces points servent d'**exemples concrets** et ne sont pas des reproches à faire au sujet.

| # | Constat | Où | Exploitable pour |
|---|---------|-----|------------------|
| E1 | Mot de passe PostgreSQL `omniretail` **en clair** dans `docker-compose.yml` ; `.env.example` existe mais n'est pas utilisé | compose | P1 (scan de configuration, secrets) |
| E2 | **Aucune `restart:` policy**, aucun healthcheck sur l'API ni sur le worker | compose | P6 (reprise automatique) |
| E3 | Conteneur API lancé en **root** (`python:3.12-slim` sans `USER`) | api/Dockerfile | P1 (Trivy, Docker Bench, Hadolint) |
| E4 | API **sans authentification** ; CORS limité à localhost mais `allow_headers=*` | app.py | Diagnostic, contrôle d'accès |
| E5 | `POST /orders` **ne décrémente ni ne réserve pas le stock** et n'empêche pas une **quantité négative** ou un client inexistant | app.py | Exigences data, règle de qualité |
| E6 | `/health` ≠ `/ready` : une supervision branchée sur `/health` **ne voit pas** une base en panne | app.py | P5 (choix de la bonne sonde) |
| E7 | Logs en fichiers **sans rotation ni durée de conservation** ; le worker écrit une ligne toutes les 15 s | logs/ | P8 (sobriété : mesurer le volume, puis rotation et niveau de log) |
| E8 | `data/backup_initial.sql` est **identique** à `seed.sql` (pas un vrai `pg_dump`) : restaurer **perd toutes les commandes créées depuis** | data/ | P6 (**RPO réel = depuis le démarrage**, d'où la nécessité de sauvegardes planifiées) |
| E9 | Aucune supervision, aucune centralisation de logs, aucune HA | A12 §4 et §6 | P5, P6 (à construire) |
| E10 | Le front contient des **`<input>` sans `<label>`** et utilise `onclick` sur des boutons | frontend/index.html | P1 bis (audit d'accessibilité automatisé : pa11y / axe) |

## 6. Idées de mise en œuvre (open source, compatibles avec le package)

> Ce sont des pistes et non des obligations. Choisir **peu d'outils**, **partagés entre les lots**, et savoir **justifier** le choix.

### Supervision et alerting (lot 3, alimente le lot 5)
- **Prometheus + Blackbox exporter** : sonde `/ready` (disponibilité réelle) et latence de `/stocks/OC-88421` (SLO < 2 s)
- **Alertmanager** ou alertes **Grafana** : règles `ready != 200 pendant 30 s`, `p95 > 2 s`
- **Loki + Promtail** (ou Grafana Alloy) : collecte de `logs/*.log`, alerte sur `PARTIAL_FAILURE`, `stale availability`, motif d'email
- Alternative légère : **Uptime Kuma** (moins riche mais simple à démontrer)
- Ajout au `docker-compose.yml` via un fichier `docker-compose.monitoring.yml` (ne pas casser le package d'origine)

### Contrôles automatisés de conformité / configuration (P1)
- **Trivy** (`trivy config .` et `trivy image`) : secrets, mauvaises configurations, CVE
- **Docker Bench for Security** / **Hadolint** : bonnes pratiques Docker / CIS
- **Script de détection de PII dans les logs** (regex email / téléphone) planifié, qui produit un indicateur « nb de lignes avec PII »
- **pa11y / axe-core / Lighthouse CI** : accessibilité du front (RGAA / WCAG)

### Continuité (lot 4)
- `pg_dump` planifié (cron ou conteneur dédié) + `pg_restore` / `psql` : mesurer **RTO** (temps de restauration) et **RPO** (données perdues)
- Ajout de `restart: unless-stopped` et de healthchecks, puis comparaison avant / après
- Script de test chronométré : arrêt (S5) → détection → reprise → contrôle fonctionnel (commande de référence `O-260802-003` lisible, création de commande OK)

### Chaîne data (lot 2)
- Ingestion du classeur A8 (Python / pandas ou DuckDB) → zones **raw / staging / curated** (schéma PostgreSQL séparé ou DuckDB)
- Contrôles qualité : **SQL**, **Great Expectations**, **Soda Core** ou tests **dbt**
- Orchestration : **cron**, **Dagster**, **Prefect** ou **Airflow** (garder simple : une planification démontrable suffit)
- Restitution : **Grafana**, **Metabase** ou **Apache Superset**

## 7. Limites à annoncer au jury (exigé par le sujet)

L'environnement ne reproduit pas les 48 magasins, les 2 entrepôts, les SaaS, les volumes de production, le réseau national, les contrats prestataires ni l'identité (IAM). Les preuves valent **à l'échelle du composant testé** : il faut le dire et expliquer comment on **extrapolerait** au SI réel.
