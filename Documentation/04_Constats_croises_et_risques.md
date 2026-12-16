# 04 — Constats croisés et risques (pré-diagnostic)

> Le sujet demande de **croiser** organisation, règles, incidents, données et environnement technique, et de **relier chaque écart à un risque, une exigence ou un impact métier**.
> Ce fichier est un **point de départ** pour le lot 1. Il faut le valider, le compléter et le prioriser en équipe.

## 1. Fil conducteur : pourquoi la marketplace change tout

La marketplace B2B va :
- **ouvrir le SI** à des partenaires externes (nouvelle surface d'attaque, nouveaux comptes externes, nouvelles API) ;
- **multiplier les flux** produit, stock et commande (les écarts de stock deviennent un problème contractuel vis-à-vis des partenaires) ;
- reposer sur le **portail B2B**, qui est déjà le maillon faible (dette technique, latence, restauration hors objectif, classé seulement N2) ;
- créer des **responsabilités RGPD partagées** (responsable de traitement / sous-traitant / responsables conjoints).

Chaque risque retenu peut être relu à travers cette question : **« qu'est-ce que ça devient quand la marketplace ouvre ? »**

## 2. Matrice de croisement des constats

| # | Thème | Règle interne (A5) | Observé (A7 / A9 / A12) | Exigence externe | Impact métier |
|---|-------|--------------------|--------------------------|------------------|---------------|
| C1 | **Fiabilité du stock** | – (aucune règle de fraîcheur) | INC-0217 : 41 commandes sans stock, batch partiel sans alerte ni retry ; écart de 0,9 à 3,8 % (A9) ; A8 : `OC-88421` affiché 31 contre 26 réellement disponibles ; scénarios S1 et S2 | ISO 27001 (A.8.16 surveillance), ITIL (gestion des événements) | **CSAT 4,32 → 2,71**, annulations, SAV (motif n°2), crédibilité de la marketplace |
| C2 | **Supervision non métier** | Logs « suffisants pour analyser un incident » | INC-0311 : `/health` UP alors que le parcours est à > 8 s ; détection par un commercial ; A12 : `/health` ≠ `/ready` ; scénario S3 | ITIL SLM, ISO 27001 A.8.16 | Comptes B2B stratégiques mécontents |
| C3 | **Habilitations / comptes externes** | Moindre privilège, revue annuelle « recommandée » ; comptes techniques **non inventoriés** | INC-0422 : compte admin prestataire actif 4 mois après la fin ; A6 T02 : accès trop larges ; A11 : identité technique de l'IA non revue | RGPD art. 32, ISO 27001 A.5.15 à A.5.18, guide d'hygiène ANSSI | **Accès admin au futur socle de la marketplace** |
| C4 | **Données personnelles dans les logs** | « Éviter les données perso » **non contrôlé** | INC-0614 : email et téléphone en clair, 90 j, accès prestataire, correctif non déployé ; scénario S4 | **RGPD art. 5.1.c (minimisation), art. 32, art. 33** (analyser s'il s'agit d'une violation à notifier) | Sanction CNIL, réputation |
| C5 | **Consentements marketing** | Conservation « conditionnée par les consentements » | INC-0726 : 316 rejets non réconciliés, clients opposés toujours actifs ; A6 T04 ; A8 : même client avec YES / NO selon la source | **RGPD art. 6, 7, 21** ; CPCE L34-5 (prospection électronique) | Prospection illégale, plaintes |
| C6 | **Doublons / référentiels** | – | A9 : 1,8 à 2,6 % de doublons ; A8 : mêmes personnes sous plusieurs `customer_id`, `erp_customer_id` partagés, SKU en double ; ERP / PIM concurrents | RGPD (exactitude, exercice des droits) ; DAMA (MDM) | Droits RGPD difficiles à exercer, KPI faux, facturation |
| C7 | **Conservation hétérogène** | Pas de politique unique ; copies techniques résiduelles | Logs 30 j / 90 j / 6 mois ; INC-0819 : 214 Go/jour, purge d'urgence ; A6 : archivage intermédiaire flou | RGPD art. 5.1.e ; recommandations CNIL sur la journalisation | **Coût +34 %**, Green IT, perte de preuves |
| C8 | **Continuité / PRA** | Pas de PRA de bout en bout ; classification non revue | INC-0529 : 6 h 35 / 4 h ; CRM jamais testé ; RTO e-commerce incohérent avec ses dépendances ; A12 : pas de restart policy, sauvegarde = seed initial | ISO 22301, ISO 27001 A.5.29 et A.5.30 | Commandes B2B bloquées ; engagements partenaires |
| C9 | **RCA et gestion des incidents** | P1 à P4 ; RCA « pas généralisée » | Tableau A7 §8 : RCA partielle, non finalisée ou en cours | ITIL (gestion des problèmes) | Incidents récurrents (7 incidents de synchro WMS) |
| C10 | **Accessibilité** | Aucun référentiel ni contrôle avant mise en production | A6 §5 : alt, couleur, clavier, labels, contrastes | **RGAA 4.1, European Accessibility Act** (applicable depuis le 28/06/2025 à l'e-commerce) | Exclusion d'utilisateurs, risque juridique |
| C11 | **Sous-traitance** | Clauses non consolidées | A6 §2 : pas de matrice unique ; prestataire avec accès aux logs contenant des données perso | RGPD art. 28 ; transferts hors EEE (chapitre V) | Responsabilités floues, notamment pour la marketplace |
| C12 | **KPI incohérents / lineage** | – | A9 §7 : 3 définitions pour « disponibilité produit » ; A3 : lineage incomplet | DAMA-DMBOK (glossaire, lineage) | Décisions sur des chiffres faux, conflits entre directions |
| C13 | **Coûts et sobriété** | Green IT non formalisé | Environnements de test 24 h/24, logs 90 j, médias en double, BI en recalcul complet | RGESN, Lean IT (gaspillage) | 49 k€/mois de cloud e-commerce, +18 %/an |
| C14 | **IA non gouvernée** | Aucun registre IA | IA-01 : biais et dérive ; IA-02 : **injection de prompt réussie**, droits non revus | RGPD, **AI Act** (transparence, art. 50), OWASP Top 10 LLM | Mauvaise priorisation SAV, fuite de données, actions non maîtrisées |
| C15 | **Sécurité de l'environnement fourni** | – | `docker-compose.yml` : mot de passe en clair `omniretail`, `.env.example` non utilisé ; API sans authentification ; CORS `allow_headers=*` | Guide d'hygiène ANSSI, CIS Docker Benchmark | Illustration concrète pour le contrôle automatisé de configuration (P1) |

## 3. Causes communes (à montrer au jury : c'est de l'analyse, pas un empilement)

```
             ┌─────────────────────────────────────────────┐
             │  CAUSES RACINES TRANSVERSES (hypothèses)    │
             └─────────────────────────────────────────────┘
 R1  Pas de standard d'intégration ni de gestion des erreurs → C1, C5, C9
 R2  Supervision technique sans indicateurs métier          → C1, C2, C9
 R3  Pas de référentiel maître (MDM) ni de data owners      → C5, C6, C12
 R4  Politiques (accès, logs, conservation) non outillées   → C3, C4, C7, C11
 R5  Pas de culture de test (restauration, accessibilité,
     IA)                                                    → C8, C10, C14
 R6  Pas de pilotage par les coûts et la valeur             → C7, C13
```

> **Distinguer symptôme, cause probable et cause démontrée** (A7 §9). Exemple pour INC-0217 :
> symptôme = commandes confirmées sans stock ; cause démontrée = batch partiellement en échec sans retry ; cause probable = absence d'alerte sur `PARTIAL_FAILURE` et de contrôle de fraîcheur ; information manquante = pourquoi 27 messages ont été rejetés.

## 4. Proposition de priorisation (à challenger)

Critères suggérés : **impact sur le lancement de la marketplace**, gravité (métier, juridique), vraisemblance (déjà arrivé ?), **effort ou délai pour une DSI de 22 personnes**.

| Priorité | Constats | Pourquoi |
|----------|----------|----------|
| **Immédiat** (quick wins, < 1 mois) | C4 (PII dans les logs), C3 (comptes externes), C5 (consentements) | **Exposition juridique en cours**, correctifs simples, déjà connus |
| **Avant l'ouverture de la marketplace** (≈ 3 mois) | C1 (stock), C2 (supervision métier), C8 (PRA du portail B2B, reclassement en N1), C11 (contrats et responsabilités) | **Conditionnent directement** la fiabilité de la marketplace |
| **Trajectoire** (6 à 18 mois) | C6 (MDM), C12 (glossaire et lineage), C7 (politique de conservation), C10 (accessibilité dans la CI), C13 (FinOps / Green IT), C14 (registre IA) | Structurant, demande de l'organisation et du budget |

## 5. Lien avec les preuves à réaliser

| Constat | Preuve qui peut le démontrer |
|---------|-----------------------------|
| C1, C2 | **P5 supervision** : alerte sur stock obsolète (S1), sur échec partiel (S2), sur latence (S3) |
| C4, C15 | **P1 contrôle automatisé** : scan des logs à la recherche de PII (S4), scan de configuration Docker (Trivy, Docker Bench) |
| C10 | **P1 bis** : audit automatisé d'accessibilité (pa11y / axe) sur `frontend/index.html` |
| C5, C6, C12 | **P2 / P4** : règle de dédoublonnage, de cohérence des consentements ou de stock dans la chaîne data, avec un taux avant / après |
| C8 | **P6** : test de restauration PostgreSQL ou arrêt de la base (S5), avec RTO / RPO mesurés |
| C7, C13 | **P8** : réduction du niveau de log, rotation et conservation, puis Mo/jour mesurés avant / après |
| C14 | **P9** : grille de conditions pour IA-01 ou IA-02 |
