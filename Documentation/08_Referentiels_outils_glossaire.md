# 08 — Référentiels, outils et glossaire

> Le sujet laisse libre le choix des référentiels et des outils, à condition de **justifier**. Ne pas tout citer : en choisir **un ou deux par thème** et les utiliser vraiment.
> Les éléments réglementaires (dates d'application, transpositions) sont à **revérifier sur les sources officielles** avant de les citer dans le dossier.

## 1. Référentiels par thème

| Thème | Référentiel | Usage dans la MSPR |
|-------|------------|---------------------|
| Analyse de risques | **EBIOS Risk Manager** (ANSSI), ISO 27005 | Méthode de la matrice de risques (lot 1). Une version allégée suffit (ateliers 1 et 2) |
| Sécurité (mesures) | **ISO 27001 / 27002:2022**, **guide d'hygiène informatique ANSSI** (42 mesures), CIS Controls | Tableau d'écarts (lot 1) : habilitations (A.5.15-18), journalisation (A.8.15), surveillance (A.8.16), sauvegardes (A.8.13) |
| Configuration | **CIS Benchmarks** (Docker, PostgreSQL) | Contrôle automatisé de configuration (lot 3) |
| Données personnelles | **RGPD** (art. 5, 6, 7, 21, 25, 28, 30, 32, 33), **recommandations CNIL** (journalisation, durées de conservation) | Lot 1, PII dans les logs, consentements |
| Prospection | **CPCE art. L34-5** | Consentement marketing (INC-0726) |
| Directive cyber | **NIS 2** : les « places de marché en ligne » figurent parmi les fournisseurs numériques concernés ; vérifier si la marketplace rend Omniretail éligible et l'état de la transposition française | Lot 1 (argument sur la marketplace) |
| Accessibilité | **RGAA 4.1** (basé sur WCAG 2.1), **European Accessibility Act** (directive 2019/882, applicable aux services d'e-commerce depuis juin 2025) | Lot 1 + audit automatisé |
| Continuité | **ISO 22301**, ISO 27031, guide PCA du SGDSN | Lot 4 : BIA, RTO / RPO, tests |
| Gouvernance des données | **DAMA-DMBOK** (rôles owner / steward, MDM, qualité, lineage, glossaire), ISO 8000 (qualité) | Lot 2 |
| Dimensions de la qualité | Exactitude, complétude, cohérence, unicité, fraîcheur, validité | Lot 2 : classer chaque règle |
| Business analysis | **BABOK**, **BPMN 2.0** | Lot 2 : besoin métier |
| Pilotage des services | **ITIL 4** (gestion des incidents, des problèmes, des événements, des niveaux de service, amélioration continue) | Lots 3 et 5 |
| Lean | **Lean IT** (valeur, 8 gaspillages, Kaizen, flux) | Lot 5 : KPI de gaspillage |
| FinOps | FinOps Framework | Lot 5 : coûts cloud |
| Green IT | **RGESN** (référentiel général d'écoconception des services numériques), GR491, loi **REEN** | Lot 5 : sobriété |
| IA (réglementation) | **AI Act** (règlement UE 2024/1689) : Omniretail est **déployeur** ; obligations de transparence (art. 50) pour les contenus générés et les interactions ; vérifier le niveau de risque de chaque cas | Lot 5 |
| IA (risques) | **OWASP Top 10 for LLM Applications** (LLM01 Prompt Injection…), **NIST AI RMF**, ISO/IEC 42001 | Lot 5 : IA-02 |
| IA (CNIL) | Fiches pratiques IA de la CNIL | Lot 5 : données personnelles et IA |

## 2. Outils open source par besoin

| Besoin | Outils | Remarque |
|--------|--------|----------|
| Supervision | Prometheus, Blackbox exporter, Node exporter, cAdvisor | cAdvisor donne aussi les métriques CPU / RAM des conteneurs (utile pour la sobriété) |
| Logs | Loki + Promtail / Grafana Alloy, ou Graylog, ou Elastic (lourd) | Loki est léger et s'intègre à Grafana |
| Alertes | Alertmanager, alertes Grafana | |
| Disponibilité simple | Uptime Kuma | Alternative rapide |
| SIEM / détection | Wazuh | Puissant mais lourd pour 17 h |
| Scan de config et vulnérabilités | **Trivy**, Docker Bench for Security, Hadolint, Lynis | Trivy détecte aussi les secrets |
| Détection de PII | Script regex Python, Microsoft Presidio | |
| Accessibilité | **pa11y**, axe-core, Lighthouse CI | Le front fourni contient des `<input>` sans label |
| Qualité des données | Great Expectations, Soda Core, tests dbt, SQL simple | |
| Transformation | dbt-core, pandas, DuckDB | |
| Orchestration | cron, Dagster, Prefect, Apache Airflow | cron suffit pour prouver l'automatisation |
| Restitution BI | Grafana, Metabase, Apache Superset | |
| Sauvegarde | pg_dump / pg_restore, pgBackRest | |
| Empreinte | Scaphandre, Cloud Carbon Footprint, `docker stats`, `du` | Pour la mesure de référence |
| Modélisation | draw.io, Mermaid, Bizagi / bpmn.io | Schémas d'architecture et BPMN |

## 3. Glossaire

| Terme | Définition |
|-------|-----------|
| **Omnicanal** | Parcours client continu entre magasin, web, B2B et SAV |
| **B2B / B2C** | Vente aux entreprises / aux particuliers |
| **Marketplace** | Plateforme où des **partenaires tiers** vendent leurs produits via Omniretail |
| **ERP** | Progiciel de gestion intégré (finance, achats, facturation) |
| **CRM** | Gestion de la relation client |
| **PIM** | Gestion de l'information produit (descriptions, attributs, médias) |
| **WMS** | Gestion d'entrepôt (stock, préparation, expédition) |
| **POS** | Point de vente (caisse en magasin) |
| **SaaS** | Logiciel hébergé par l'éditeur, en abonnement |
| **DWH / Data warehouse** | Entrepôt de données structurées pour la BI |
| **Data lake** | Stockage de données brutes, tous formats |
| **Lineage** | Traçabilité de l'origine et des transformations d'une donnée |
| **MDM** | Master Data Management : référentiel maître unique (client, produit) |
| **Data owner / steward** | Responsable métier d'un domaine de données / gardien opérationnel de sa qualité |
| **SKU** | Référence produit unique (*Stock Keeping Unit*) |
| **Batch** | Traitement par lots planifié (opposé au temps réel) |
| **Liveness / Readiness** | « le processus répond » / « le service est réellement utilisable » (`/health` / `/ready`) |
| **SLA / SLO / SLI** | Engagement de service / objectif interne / indicateur mesuré |
| **p95** | 95ᵉ percentile : 95 % des requêtes sont plus rapides que cette valeur |
| **MTTR** | Temps moyen de résolution |
| **RCA** | Analyse de cause racine (*Root Cause Analysis*) |
| **P1 à P4** | Priorités d'incident chez Omniretail (A5 §6) |
| **PCA / PRA** | Plan de continuité / plan de reprise d'activité |
| **BIA** | *Business Impact Analysis* : analyse d'impact métier qui fonde la criticité |
| **RTO** | Durée maximale d'interruption admissible (temps pour revenir) |
| **RPO** | Perte de données maximale admissible (âge de la dernière sauvegarde utilisable) |
| **PII / DCP** | Données à caractère personnel |
| **Pseudonymisation** | Remplacer un identifiant par un alias (reste une donnée personnelle, contrairement à l'anonymisation) |
| **Registre des traitements** | Inventaire RGPD obligatoire (art. 30) des traitements de données personnelles |
| **Responsable de traitement / sous-traitant** | Qui décide des finalités / qui traite pour le compte d'un autre (art. 28) |
| **EEE** | Espace économique européen (transferts hors EEE encadrés) |
| **Moindre privilège** | N'accorder que les droits strictement nécessaires |
| **Compte de service** | Compte technique utilisé par une application, pas par une personne |
| **RAG** | *Retrieval-Augmented Generation* : l'IA cherche dans une base documentaire avant de répondre (IA-02) |
| **Injection de prompt** | Instruction malveillante cachée dans un contenu (document, ticket) que l'IA exécute (A11 §3.5) |
| **Hallucination** | Réponse d'IA plausible mais fausse ou non sourcée |
| **Dérive (drift)** | Baisse de performance d'un modèle quand les données réelles changent (IA-01) |
| **Faux négatif / faux positif** | Urgence non détectée / urgence détectée à tort |
| **Human-in-the-loop** | Validation humaine obligatoire avant l'effet d'une décision d'IA |
| **Green IT / sobriété numérique** | Réduction de l'empreinte environnementale du numérique |
| **FinOps** | Pilotage financier du cloud |
| **Lean IT** | Application du Lean à l'IT : valeur, élimination des gaspillages, amélioration continue |
| **ITIL** | Référentiel de bonnes pratiques de gestion des services IT |
| **Émulation** | Reproduction simplifiée d'un composant réel (autorisée si signalée, avec ses limites) |
