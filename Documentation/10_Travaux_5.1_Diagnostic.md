# 10 — Travaux 5.1 : périmètre de décision et diagnostic

> Rappel du sujet (§5.1) : « établir un diagnostic suffisamment solide pour permettre à la DSI de décider », en croisant organisation, règles, incidents, données et technique. **Pas d'audit exhaustif** : il faut **choisir une profondeur et l'expliquer**.
> Livrable associé : **7.1** (compétences EISI3.1 et EISI3.3).

## Ce que 5.1 exige (la checklist)

| # | Attendu du sujet | Formulation exacte |
|---|------------------|--------------------|
| D1 | Actifs sensibles | « Identifier les actifs, services, données et dépendances les plus sensibles » |
| D2 | Risques et écarts | « Analyser les principaux risques et écarts », chacun **relié à un risque, une exigence ou un impact métier** |
| D3 | Référentiels | « Mettre en regard les pratiques observées avec des référentiels ou méthodes que vous aurez choisis » |
| D4 | Conformité | « Vérifier la prise en compte des exigences relatives à la **protection des données**, à la **cybersécurité** et à l'**accessibilité numérique** » |
| D5 | Priorisation | « Hiérarchiser les actions à engager » |
| D6 | Contrôle automatisé | « Au moins un **contrôle automatisé de conformité ou de configuration** », résultat **interprété** dans le contexte Omniretail |
| D7 | Profondeur | « Choisir un niveau de profondeur compatible avec le temps disponible et **expliquer ce choix** » |

---

## Étape 1 — Les couches d'analyse disponibles

Un SI s'analyse classiquement en **couches horizontales** (modèle d'urbanisation : du métier vers la technique). Voici celles que les annexes permettent réellement d'analyser :

| # | Couche | Ce qu'on y analyse | Sources disponibles | Preuves concrètes (incidents, données) | Testable sur Docker ? | Référentiel adapté |
|---|--------|--------------------|---------------------|----------------------------------------|----------------------|--------------------|
| **L1** | **Métier / processus** | Parcours client → SAV, étapes, acteurs, impacts métier, définitions des KPI | A1 §7, A4 §1, A2 §3, A9 §4 et §7 | CSAT 2,71 en cas d'anomalie de stock ; 3 définitions de « disponibilité produit » | Partiellement (le front simule le parcours) | BPMN, ITIL (impact) |
| **L2** | **Organisation / gouvernance** | Rôles, responsabilités, règles internes et leur application réelle, processus (revue des droits, RCA, gestion des changements) | A2, A5, A6 §2, A10 §7 | INC-0422 (revue des comptes), RCA non finalisées (A7 §8), pas de PRA de bout en bout | Non | ISO 27001 (clauses 5 à 10), ITIL, COBIT |
| **L3** | **Applicative / fonctionnelle** | Applications du périmètre, propriétaires, hébergement, criticité, dette technique | A3, A10 §2 | Portail B2B : dette, latence, classé N2 | Oui (API) | Cartographie, BIA |
| **L4** | **Intégration / flux** | API, batchs, fichiers, gestion des erreurs, reprise, identifiants transverses | A3 §2-3, A4 §2 à §8 | INC-0217 (batch partiel sans retry), INC-0726 (316 rejets non réconciliés) | **Oui** (worker, S1, S2) | Bonnes pratiques d'intégration, ITIL (événements) |
| **L5** | **Données** | Qualité, référentiels, sources de vérité, données personnelles, conservation | A8 (+ xlsx), A6 §1 et §3, A9 §3 | Doublons, consentements contradictoires, survente `OC-88421` | **Oui** (classeur + base) | DAMA-DMBOK, RGPD |
| **L6** | **Infrastructure / exploitation** | Hébergement, sauvegardes, supervision, journalisation, capacité, coûts | A3, A5 §2 et §4, A9 §1 et §5, A10 §3, A12 | INC-0311 (health UP mais lent), INC-0529 (restauration 6 h 35), INC-0819 (logs saturés) | **Oui** (compose, logs, S3, S5) | ISO 27002 (8.13 à 8.16), CIS Benchmarks |
| **L7** | **Sécurité / conformité** (transverse) | Accès, comptes externes et techniques, PII dans les logs, configuration, RGPD, accessibilité, sous-traitance | A5 §1-2, A6, A7, A12 §7 | INC-0422, INC-0614, constats d'accessibilité | **Oui** (Trivy, scan PII, pa11y) | ISO 27002, guide d'hygiène ANSSI, RGPD, RGAA |

> **Point important** : le sujet (§7.1) exige de **croiser les dimensions organisationnelles et techniques**. Analyser **une seule couche** (par exemple uniquement l'infrastructure) ne suffit pas. Le bon choix est de réduire le **périmètre fonctionnel**, pas le nombre de couches.

---

## Étape 2 — Choisir le périmètre : une tranche verticale

Au lieu d'analyser une couche sur tout le SI, on choisit **une tranche du parcours** et on la traverse **sur toutes les couches** L1 à L7. C'est ce qui permet d'expliquer le choix de profondeur (D7).

### Les tranches possibles

| Option | Tranche analysée | Applications concernées | Incidents couverts | Couverture Docker / A8 | Lien avec la marketplace | Effort |
|--------|------------------|-------------------------|--------------------|------------------------|--------------------------|--------|
| **A** | **Disponibilité du stock → prise de commande** (B2C + B2B) | WMS, service de disponibilité, e-commerce, portail B2B, ERP | INC-0217, 0311, 0529, 0614 (logs de commande en S4) | **Excellente** (produits, stocks, commandes ; S1 à S5) | **Forte** : les partenaires publieront du stock et recevront des commandes | Moyen |
| **B** | **Client et compte → consentement** (référentiels client, RGPD) | CRM, e-commerce, portail B2B, marketing automation, ERP | INC-0726, 0614, 0422 | Bonne côté A8 (CLIENTS), faible côté Docker | Moyenne (comptes partenaires) | Moyen |
| **C** | **Portail B2B, socle de la future marketplace** | Portail B2B, ERP, CRM, identité | INC-0311, 0422, 0529 | Moyenne (Docker n'est pas le portail B2B, émulation à justifier) | **Très forte** | Moyen à élevé |
| **D** | **SAV et retours** | Ticketing, CRM, ERP, WMS, IA-01 / IA-02 | INC-0614, 0726 | Faible (`/sav` seulement) | Faible | Moyen |
| **E** | **Tout le périmètre, en surface** | Toutes | Toutes | Partielle | Indirecte | Élevé, avec un risque de survol |

### Recommandation : option A, complétée de deux points transverses

**Périmètre retenu proposé : « Disponibilité du stock et prise de commande, B2C et B2B ».**

Pourquoi :
1. C'est le **premier fait cité** par la direction (commandes acceptées sans stock) et l'impact le plus chiffré (41 commandes, CSAT 4,32 → 2,71)
2. C'est **exactement ce que reproduit l'environnement Docker** (stocks, commandes, worker de synchronisation, S1 à S5) : les preuves des travaux 5.3, 5.4 et 5.6 seront dans la continuité
3. Le classeur A8 contient la preuve dans les données (`OC-88421` : 31 affiché contre 26)
4. C'est le cœur de la **marketplace** : des partenaires externes qui publient du stock et reçoivent des commandes
5. Il touche les **5 couches** et les **3 conformités** (données personnelles des clients et des logs, cybersécurité des accès et API, accessibilité des parcours de commande e-commerce et B2B)

**Inclus en transverse** (car ils touchent ce périmètre) : habilitations et comptes externes des applications du périmètre (INC-0422 sur l'admin du portail B2B), journalisation et PII dans les logs (INC-0614 / S4), accessibilité des parcours de commande.

**Exclus explicitement** (à écrire dans le dossier, avec la raison) : livraison et transporteurs, marketing automation (sauf consentement comme risque RGPD connexe), PIM et médias (traités dans 5.6 sobriété), POS des magasins, Microsoft 365, IA (traitée en section 6).

> Si le groupe préfère l'option C (portail B2B), la répartition ci-dessous reste valable : seules les sources changent.

---

## Étape 3 — Répartition de 5.1 entre les 5 membres

Principe : **chacun prend une ou deux couches de la tranche retenue** (analyse en profondeur) **et une responsabilité transverse de 5.1** (D1 à D7). Tout le monde alimente **le même registre de risques** (format au §4).

| Membre | Couches analysées | Responsabilité transverse 5.1 | Sources principales |
|--------|-------------------|-------------------------------|---------------------|
| **M1** | **L1 Métier** + **L2 Organisation** | **D5 priorisation** + **D7 justification du périmètre** (coordinateur 5.1) | A1, A2, A5, A7 §8, A9 §4 et §7 |
| **M2** | **L3 Applicative** + **L4 Intégration / flux** | **D1 cartographie des actifs et dépendances sensibles** | A3, A4, A10 §4, worker Docker |
| **M3** | **L5 Données** | **D4a conformité protection des données (RGPD)** | A6 §1 à §3, A8 + xlsx, A9 §3 |
| **M4** | **L6 Infrastructure / exploitation** | **D6 contrôle automatisé** (exécution + interprétation) | A5 §2 et §4, A9, A10, A12, package Docker |
| **M5** | **L7 Sécurité / conformité** | **D3 référentiels** + **D4b cybersécurité** + **D4c accessibilité** | A5 §1, A6 §4-5, A7, front Docker |

### Détail par membre

#### M1 — Métier, organisation, priorisation (coordinateur)
- Modéliser le **parcours** stock → disponibilité → commande (B2C et B2B) avec ses acteurs (Caron, Benali, Perrin, Millot)
- Confronter les **règles internes A5** à la réalité observée (revue des habilitations sur demande seulement, RCA non systématiques, criticité non revue, pas de PRA de bout en bout)
- Qualifier l'**impact métier** de chaque risque remonté par les autres (CA, satisfaction, B2B, juridique, marketplace)
- **Consolider la matrice de risques** et proposer la **priorisation** (immédiat / avant marketplace / trajectoire)
- Rédiger la **justification du périmètre et de la profondeur** (D7)
- **Sorties** : schéma du parcours, analyse organisationnelle, matrice consolidée, top 8 à 10 des risques priorisés

#### M2 — Applications, flux, actifs sensibles
- Inventorier les **applications du périmètre** (WMS, disponibilité, e-commerce, portail B2B, ERP) : propriétaire métier, responsable SI, hébergement, criticité A10
- Analyser les **flux** stock et commande (A4 §4-5) : mode d'échange, gestion des erreurs, retry, identifiant transverse, journalisation
- Analyser INC-0217 en distinguant **symptôme / cause démontrée / cause probable / information manquante**
- Repérer les **dépendances critiques** et les incohérences (ex. e-commerce RTO 2 h, mais dépend de services à RTO plus longs)
- **Sorties** : **cartographie des actifs sensibles** (D1), schéma des flux et dépendances, risques L3/L4

#### M3 — Données et RGPD
- Profiler le classeur A8 sur **STOCKS, COMMANDES, CLIENTS** (base : fichier 06) : survente, intégrité référentielle, commandes `FAILED` confirmées, doublons
- **Qualifier** chaque écart : vraie erreur, effet de temporalité ou règle métier ?
- Identifier **les données sensibles** du périmètre et leur source de vérité (qui fait foi pour le stock ? pour le client ?)
- Conformité RGPD : registre T01 / T02 (+ T04 pour le consentement), minimisation, conservation, archivage intermédiaire, exercice des droits, **rôles RGPD avec les partenaires marketplace** (art. 26 et 28), transferts hors EEE
- **Sorties** : résultats chiffrés du profilage, tableau des écarts RGPD, risques L5

#### M4 — Infrastructure, exploitation, contrôle automatisé
- Analyser sauvegardes, supervision, journalisation (durées, volumes, coûts) et continuité des services du périmètre (A5, A9, A10)
- Lancer l'environnement Docker, observer `/health` vs `/ready`, les logs, l'absence de supervision, de restart policy et de vraie sauvegarde
- **Exécuter le contrôle automatisé (D6)** : par exemple **Trivy** (`trivy config` + `trivy image`) et/ou **Docker Bench**, et un **scan de PII dans les logs** après activation de S4
- **Interpréter** les résultats dans le contexte Omniretail : quels constats sont transposables au SI réel ? lesquels sont propres au package pédagogique ?
- **Sorties** : rapport du contrôle automatisé + interprétation, risques L6

#### M5 — Sécurité, conformité, référentiels
- Habilitations : comptes externes et techniques (INC-0422, A5 §1, A3 §4), accès trop larges (A6 T02)
- Données personnelles dans les logs (INC-0614) : analyse cyber + lien avec M3 pour le RGPD
- Surface d'exposition de la marketplace : API, comptes partenaires, NIS 2 (places de marché en ligne)
- **Accessibilité** : constats A6 §5 sur e-commerce et portail B2B + audit automatisé **pa11y / axe** sur le front (un 2ᵉ contrôle automatisé)
- **Choisir les référentiels (D3)** et construire la grille de mise en regard (ex. ISO 27002:2022 ou guide d'hygiène ANSSI pour la cyber, RGAA 4.1 pour l'accessibilité)
- **Sorties** : tableau pratiques / référentiel / écart, audit d'accessibilité, risques L7

---

## Étape 4 — Format commun (à fixer avant de commencer)

### Registre des risques (un seul fichier partagé)

| ID | Couche | Constat | Preuve (annexe, incident, donnée, test) | Risque | Exigence / référentiel | Impact métier | V | I | Score | Priorité | Auteur |
|----|--------|---------|------------------------------------------|--------|------------------------|---------------|---|---|-------|----------|--------|
| R01 | L4 | Batch de stock en échec partiel sans alerte ni retry | INC-0217, log `retry_policy=NONE`, S2 | Survente | ISO 27002 8.16 | 41 commandes, CSAT 2,71 | 4 | 3 | 12 | Avant marketplace | M2 |

### Échelles de cotation communes

| Note | Vraisemblance (V) | Impact (I) |
|------|-------------------|------------|
| 1 | Jamais observé, peu plausible | Gêne interne, sans effet client |
| 2 | Plausible, non observé | Dégradation limitée, contournement facile |
| 3 | Déjà observé une fois | Impact client ou B2B réel, ou non-conformité mineure |
| 4 | Observé plusieurs fois ou en cours | Commandes perdues ou erronées, violation RGPD, blocage de la marketplace |

**Priorité** : score ≥ 12 ou exposition juridique en cours = **immédiat** ; 8 à 11 = **avant la marketplace (3 mois)** ; < 8 = **trajectoire**. Ce sont des seuils proposés : la méthode doit pouvoir être justifiée devant le jury.

---

## Étape 5 — Déroulé proposé (≈ 3 h)

| Durée | Activité | Qui |
|-------|----------|-----|
| 20 min | Valider l'option de périmètre, les exclusions, le format du registre et l'échelle | Tous (animé par M1) |
| 1 h 30 | Analyse par couche, alimentation du registre ; M4 lance le contrôle automatisé dès le début | Chacun sur ses couches |
| 15 min | Point d'étape : doublons de risques, causes communes | Tous |
| 40 min | Cotation collective des risques, priorisation, rédaction des sorties | M1 consolide, les autres rédigent leur section |
| 15 min | Relecture croisée : chaque membre relit la section d'un autre | Tous |

## Livrable 7.1 obtenu à la fin

1. Périmètre retenu, profondeur et exclusions justifiées (M1)
2. Cartographie des actifs, services, données et dépendances sensibles (M2)
3. Analyse par couche : métier et organisation (M1), applications et flux (M2), données (M3), infrastructure (M4), sécurité (M5)
4. Mise en regard avec les référentiels (M5)
5. Conformité : RGPD (M3), cybersécurité et accessibilité (M5)
6. Contrôle automatisé et son interprétation (M4)
7. Registre des risques coté + priorisation (M1)
