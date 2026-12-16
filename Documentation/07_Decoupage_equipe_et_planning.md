# 07 — Découpage de l'équipe (5 personnes) et planning

## 1. Principe du découpage

Le sujet est naturellement découpé en **5 livrables (7.1 à 7.5)**, ce qui donne **5 lots, un par personne**. Mais :
- les lots sont **interdépendants** (le tableau de bord du lot 5 consomme les sorties des lots 2, 3 et 4 ; le diagnostic du lot 1 oriente les choix de tous) ;
- le jury interroge **collectivement** : **chacun doit pouvoir expliquer le travail des autres** ;
- on vise une **stack technique commune**, pour éviter 5 outils différents à intégrer à la fin.

## 2. Les 5 lots

### Lot 1 — Diagnostic, conformité et coordination (livrable 7.1)
**Profil** : à l'aise avec l'analyse de risques, le RGPD, la synthèse ; joue aussi le rôle de chef de projet.
**Compétences** : EISI3.1, EISI3.3

| Tâches | Sortie |
|--------|--------|
| Définir le périmètre retenu et la profondeur d'analyse (justifiée) | Note de cadrage (1 page) |
| Cartographier les actifs, services, données et dépendances critiques (A3, A4, A10) | Schéma des actifs critiques |
| Construire la matrice de risques à partir du fichier 04 (vraisemblance × impact) | Matrice + top 8 à 10 des risques |
| Confronter aux référentiels : ISO 27001/27002 (ou guide d'hygiène ANSSI), RGPD (A6), RGAA (A6 §5) | Tableau écart / référentiel / risque |
| Hiérarchiser les actions (immédiat / 3 mois / long terme) | Entrée de la feuille de route (avec le lot 5) |
| Analyse de conformité de la marketplace : rôles RGPD, sous-traitance, transferts hors EEE | Section dédiée |
| **Interpréter** les résultats du contrôle automatisé (produit par le lot 3) dans le contexte Omniretail | Paragraphe d'analyse |
| Coordination : suivi d'avancement, intégration du dossier, trame de la soutenance | Dossier final + slides |

**Annexes à maîtriser** : A1, A2, A3, A4, A5, A6, A7

---

### Lot 2 — Gouvernance et architecture data (livrable 7.2)
**Profil** : data / BI, SQL, Python.
**Compétences** : EISI3.5, EISI3.6, EISI3.7, EISI3.8 (c'est le livrable le plus lourd en compétences)

| Tâches | Sortie |
|--------|--------|
| **Besoin métier (P3)** : par ex. « fiabiliser la disponibilité affichée » (Julien Caron + Nadia Benali) ou « garantir le respect des oppositions marketing » (Tavernier + Benali). Simuler un entretien ou atelier, modéliser le flux (BPMN), écrire 4 à 6 exigences data vérifiables | Fiche besoin + schéma + exigences |
| Règles de gouvernance opérationnelles : data owners / stewards par domaine (noms A2), source de vérité par attribut, conservation, accès, glossaire (résoudre les 3 définitions de A9 §7) | Tableau RACI data + glossaire |
| Trajectoire stratégique : priorisation des domaines (client / produit / commande / stock) par valeur × faisabilité × coût × contrainte réglementaire | Matrice de priorisation |
| Architecture décisionnelle **cible** : sources, ingestion, zones (raw / staging / curated), qualité, sécurité (pseudonymisation, RBAC), exposition, interopérabilité | Schéma d'architecture |
| **Chaîne data minimale (P4)** : ingestion automatique d'A8, contrôles qualité, restitution | Code + démo |
| **Règle de gouvernance appliquée et mesurée (P2)** : avant / après (cf. 06 §3) | Résultat chiffré |
| Exposer les indicateurs qualité (table ou vue) **pour le tableau de bord du lot 5** | Table `kpi_data_quality` |

**Annexes à maîtriser** : A2, A3, A4, A6 (T05), A8, A9 §3 et §7

---

### Lot 3 — Surveillance, protection et contrôle automatisé (livrable 7.3)
**Profil** : DevOps / sécurité / système, à l'aise avec Docker.
**Compétences** : EISI3.2, EISI3.3

| Tâches | Sortie |
|--------|--------|
| Installer l'environnement en premier et vérifier qu'il tourne **chez tous** les membres (support aux autres) | Environnement OK |
| Choisir et **justifier** le point de contrôle prioritaire (ex. disponibilité réelle et fraîcheur du stock, en lien avec C1 et C2) | Justification |
| Déployer la supervision (ex. Prometheus + Blackbox + Grafana + Loki) dans un compose additionnel | `docker-compose.monitoring.yml` |
| Règles d'alerte : `/ready` KO, latence > SLO, `PARTIAL_FAILURE`, `stale availability` | Règles + captures |
| **Démontrer** : déclencher S1, S2 et S3, montrer l'alerte, puis reset | Démo + captures / vidéo |
| **Contrôle automatisé de conformité (P1)** : détecteur de PII dans les logs (S4) **et/ou** Trivy / Docker Bench sur la configuration **et/ou** pa11y sur le front | Rapport + indicateur |
| Procédure d'exploitation : qui reçoit l'alerte, quelle priorité ITIL, quelle action | Fiche réflexe |
| Exposer les métriques (dispo, latence, nb d'alertes, nb de PII) **pour le lot 5** | Datasource Grafana / Prometheus |

**Annexes à maîtriser** : A4 §9, A5 §1-2, A7, A12

---

### Lot 4 — Continuité et résilience (livrable 7.4)
**Profil** : système / base de données, rigoureux sur la mesure.
**Compétences** : EISI3.4

| Tâches | Sortie |
|--------|--------|
| Choisir le service testé et **le justifier** (ex. base de commandes, liée au scénario C d'A10 ; ou portail B2B, à reclasser N1 à cause de la marketplace) | Justification |
| Revoir la criticité (A10) et proposer des **RTO / RPO** cohérents, y compris l'incohérence des dépendances de l'e-commerce | Tableau critique révisé |
| Écrire le **scénario de test** et les **critères de réussite** techniques **et métier** | Fiche de test |
| Mettre en place une vraie sauvegarde (`pg_dump` planifié) : le `backup_initial.sql` fourni n'est qu'un seed | Script de sauvegarde |
| **Exécuter** : S5 (arrêt de la base) et/ou perte de données, puis restauration, en **chronométrant** (RTO) et en **comptant les données perdues** (RPO) | Compte rendu chronologique (format A7 INC-0529) |
| Comparer avant / après durcissement (`restart:`, healthchecks, procédure) | Écarts + gains |
| Recommandations : PRA de bout en bout, tests périodiques, CRM SaaS (export indépendant) | Section recommandations |
| Fournir le **RTO / RPO mesuré** et la date du dernier test **au lot 5** | Données du tableau de bord |

**Annexes à maîtriser** : A3, A5 §4-5, A7 (INC-0529), A10, A12 §6

---

### Lot 5 — Pilotage, sobriété, IA et feuille de route (livrable 7.5 + section 6)
**Profil** : vision globale, BI / dashboard, intérêt pour Green IT et IA.
**Compétences** : EISI3.9, EISI3.10

| Tâches | Sortie |
|--------|--------|
| Sélectionner **8 à 12 KPI** couvrant les 6 dimensions, chacun avec définition, source, fréquence, seuil et responsable | Fiche KPI |
| Construire le **tableau de bord** (Grafana / Metabase), alimenté **automatiquement** par les lots 2, 3 et 4 | Dashboard + démo |
| **Action de sobriété (P8)** : ex. volume de logs (E7 / INC-0819). Mesurer le volume par jour, réduire le niveau de log, mettre en place la rotation et la conservation, puis remesurer. Expliquer l'arbitrage (moins de logs = moins de preuves ?) | Avant / après chiffré + arbitrage |
| Extrapoler à l'échelle Omniretail (ex. 214 Go/jour et 4 700 €/mois de logs, A7 et A9) | Estimation des gains |
| **Analyse IA (P9)** : IA-01 et IA-02 (données, biais, transparence, humain, sécurité, AI Act / RGPD, coût). Pour au moins un cas : jusqu'où automatiser, où valider, quels contrôles dans le temps, quels critères de suspension | Grille + position argumentée |
| **Feuille de route** : immédiat / 3 mois / long terme, avec responsable (nom A2), indicateur et dépendances | Roadmap |

**Annexes à maîtriser** : A2, A5 §7, A6 §6, A9, A11

---

## 3. Dépendances entre lots

```
                 ┌──────────────┐
                 │ LOT 1        │  périmètre, top risques, priorités
                 │ Diagnostic   │──────────────────────────────┐
                 └──────┬───────┘                              │
         oriente les    │ choix                                │
     ┌──────────────────┼──────────────────┐                   │
     ▼                  ▼                  ▼                   ▼
┌─────────┐       ┌───────────┐      ┌────────────┐      ┌───────────┐
│ LOT 2   │       │ LOT 3     │      │ LOT 4      │      │ LOT 5     │
│ Data    │       │ Supervision│     │ Continuité │      │ Pilotage  │
└────┬────┘       └─────┬─────┘      └─────┬──────┘      └─────▲─────┘
     │ KPI qualité      │ dispo, latence,  │ RTO/RPO mesurés    │
     │ données          │ alertes, PII     │                    │
     └──────────────────┴──────────────────┴────────────────────┘
                                  │
                   LOT 3 → LOT 1 : résultat du contrôle automatisé à interpréter
                   LOT 3 → tous   : environnement Docker fonctionnel
                   LOT 4 ↔ LOT 3  : la supervision détecte la panne et horodate le RTO
                   tous  → LOT 5  : actions de la feuille de route
```

**Points de synchronisation obligatoires :**
1. **Fin de la séance 1** : périmètre et top risques validés (lot 1), stack commune décidée, environnement OK chez tous
2. **Milieu de projet** : contrat d'interface des données pour le tableau de bord (quelle table ou métrique chaque lot expose, sous quel nom)
3. **Avant-dernière séance** : intégration du tableau de bord et répétition des démos

## 4. Stack commune recommandée (à valider ensemble)

> Un choix possible, cohérent et open source. L'important est d'en choisir **une** et de **la justifier**.

| Besoin | Proposition | Utilisé par |
|--------|-------------|-------------|
| Supervision et métriques | Prometheus + Blackbox exporter | Lots 3, 4, 5 |
| Logs | Loki + Promtail (ou Alloy) | Lots 3, 5 |
| Alertes et tableau de bord | **Grafana** (un seul outil pour l'alerte et le pilotage) | Lots 3, 5 |
| Chaîne data | Python (pandas) ou dbt, cible PostgreSQL (schéma `dwh` séparé) ou DuckDB, avec planification cron / Dagster | Lots 2, 5 |
| Contrôles conformité | Trivy, script PII, pa11y | Lots 3, 1 |
| Sauvegarde | `pg_dump` / `pg_restore` planifiés | Lot 4 |
| Partage | Un dépôt **Git** commun, un dossier par lot | Tous |

Avantage : **Grafana** peut lire à la fois Prometheus (lots 3 et 4), Loki (lots 3 et 5) et PostgreSQL (lot 2), ce qui donne un tableau de bord unique alimenté automatiquement.

## 5. Planning indicatif sur 17 h

| Séance | Durée | Objectif | Livrables intermédiaires |
|--------|-------|----------|--------------------------|
| **S1 — Cadrage** | 3 h | Lecture commune de ce dossier ; chacun lit ses annexes ; environnement lancé chez tous ; **choix du périmètre, du top risques et de la stack** | Note de cadrage, répartition validée, environnement OK |
| **S2 — Analyse et conception** | 3 h | Lot 1 : matrice de risques ; Lot 2 : besoin métier + architecture ; Lot 3 : supervision installée ; Lot 4 : scénario de test + RTO / RPO cibles ; Lot 5 : liste des KPI + baseline de sobriété | Brouillons de chaque section |
| **S3 — Réalisation** | 4 h | Construire les preuves : chaîne data, alertes, test de reprise exécuté, action de sobriété, analyse IA | Preuves fonctionnelles + captures |
| **S4 — Intégration** | 3 h | Tableau de bord branché sur les sorties de tous ; feuille de route consolidée ; interprétation du contrôle automatisé | Dashboard, roadmap |
| **S5 — Finalisation** | 2 h | Rédaction et relecture croisée du dossier ; slides | Dossier final |
| **S6 — Répétition** | 2 h | 2 répétitions chronométrées (20 min) + **simulation des questions du jury** (chacun interroge un autre sur son lot) | Prêts |

## 6. Règles de fonctionnement suggérées

- **Relecture croisée** : chaque lot est relu par un binôme (1↔5, 2↔3, 3↔4, 4↔2, 5↔1), qui doit pouvoir l'expliquer à l'oral
- **Capture systématique** : chaque démo est filmée ou capturée (plan B pour le jour J)
- **Traçabilité de l'IA** : chacun note ses usages significatifs d'IA générative (exigé par le sujet)
- **Émulations** : toute émulation est signalée avec ses limites (exigé par le sujet)
- **Noms réels de l'organigramme** dans la feuille de route et le RACI (montre qu'on a intégré le contexte)

## 7. Questions probables du jury (à préparer collectivement)

- Pourquoi ce périmètre et cette profondeur ? Qu'avez-vous volontairement laissé de côté ?
- Pourquoi ce risque est-il prioritaire sur cet autre ?
- Quel référentiel avez-vous utilisé, et pourquoi celui-là ?
- Votre contrôle automatisé : que montre le résultat, et que fait-on ensuite ?
- Qui reçoit l'alerte ? Que fait-il ? Quel est le risque de faux positif ?
- Comment avez-vous mesuré le RTO ? Le RPO ? Votre test est-il représentatif du SI réel ?
- Cet écart de données est-il une vraie erreur ou un effet de temporalité ?
- Qui est data owner du stock ? Qui arbitre entre ERP et PIM ?
- Le gain de sobriété dégrade-t-il la capacité d'investigation ?
- IA-02 : pourquoi ne pas l'autoriser à envoyer directement la réponse ? Que faire après l'injection de prompt ?
- Combien coûte votre feuille de route ? Est-elle tenable avec 22 personnes ?
- Pouvez-vous refaire cette manipulation devant nous, sans l'IA ?
