# 09 — Découpage par étape : chacun travaille sur chaque étape

> Alternative au découpage « une personne = un livrable » du fichier 07.
> Ici, **chaque étape est découpée en 5 sous-sujets** : tout le monde contribue à chaque livrable.
> Avantage majeur pour l'oral : le jury interroge collectivement, et chacun aura touché à tout.

## 1. Le principe : 5 axes thématiques × 6 étapes

Pour que ça reste cohérent, chaque personne garde **le même axe thématique** d'une étape à l'autre (son fil rouge). À chaque étape, elle traite la partie de l'étape qui concerne son axe.
De plus, chaque personne est **intégratrice (★)** d'une étape : elle assemble les 5 contributions et présente ce livrable à la soutenance.

| Personne | Axe thématique (fil rouge) | Constats du fichier 04 | Intégrateur ★ de |
|----------|----------------------------|------------------------|------------------|
| **A** | **Stock et flux de commande** (parcours métier, supply chain) | C1, C2, C9 | 7.1 Diagnostic |
| **B** | **Données clients et RGPD** (consentements, doublons, droits, sous-traitance) | C5, C6, C11 | 7.2 Gouvernance data |
| **C** | **Sécurité** (accès, logs, configuration, IA côté sécurité) | C3, C4, C15 | 7.3 Surveillance |
| **D** | **Continuité, infrastructure et portail B2B / marketplace** | C8 | 7.4 Continuité |
| **E** | **Pilotage, coûts, Green IT, accessibilité** | C7, C10, C12, C13 | 7.5 Pilotage |

> Répartir les axes selon les profils : C et D plutôt système / DevOps, B et E plutôt data, A plutôt métier / analyse.

## 2. Vue d'ensemble (la matrice)

| Étape | A — Stock / flux | B — Clients / RGPD | C — Sécurité | D — Continuité / B2B | E — Pilotage / Green |
|-------|------------------|--------------------|--------------|----------------------|----------------------|
| **0. Cadrage** (1 h 30) | Fiche A4 + A7 | Fiche A6 + A8 | Fiche A5 + A12, **lance Docker chez tous** | Fiche A3 + A10 | Fiche A2 + A9 + A11, tableau de suivi |
| **1. Diagnostic 7.1** (2 h 30) | ★ Risques stock / flux + **consolidation de la matrice** | Conformité RGPD (registre T01-T05, marketplace) | Écarts ISO 27002 / ANSSI + **contrôle automatisé (Trivy, PII)** | Actifs critiques, dépendances, criticité | Accessibilité (**audit pa11y**), coûts, risques IA |
| **2. Data 7.2** (3 h 30) | **Besoin métier** stock (BPMN + exigences) + règle R-STK-01 | ★ Règles de gouvernance (RACI) + **règle R-CLI appliquée et mesurée** | Sécurité des données : pseudonymisation, droits d'accès | **Architecture cible** + priorisation des domaines | **Chaîne technique** : ingestion, orchestration, restitution, glossaire |
| **3. Surveillance 7.3** (3 h) | Alertes métier stock (S1, S2) | Détection de PII dans les logs (S4) + analyse RGPD | ★ **Stack de supervision** + intégration des alertes | Sondes dispo / latence `/ready` (S3) | Fiche d'exploitation ITIL |
| **4. Continuité 7.4** (2 h) | Critères de réussite **métier** | Conformité des sauvegardes (DCP, RPO consentements, CRM SaaS) | Durcissement (secrets, non-root) + nouveau scan | ★ **Scénario, sauvegarde, test chronométré, compte rendu** | Horodatage via la supervision + recommandations PRA |
| **5. Pilotage 7.5** (2 h 30) | KPI service + données, branchés dans le tableau de bord | **Analyse IA-01** (classification de tickets) | **Analyse IA-02** (assistant RAG) | **Feuille de route consolidée** + KPI de continuité | ★ **Action de sobriété mesurée** + KPI coût / green / UX + tableau de bord final |
| **6. Dossier et oral** (2 h) | Rédige ses parties, relit 7.5 | Rédige ses parties, relit 7.1 | Rédige ses parties, relit 7.4 | Rédige ses parties, relit 7.3 | Rédige ses parties, relit 7.2 |

Total : **17 h**.

---

## 3. Détail étape par étape

### Étape 0 — Cadrage (1 h 30, tous ensemble)
Chacun lit **ses annexes** et fait une **restitution de 5 min** aux autres (fiche d'une page : ce qu'il faut retenir, les chiffres clés, les pièges).

| Qui | Annexes | Tâche en plus |
|-----|---------|---------------|
| A | A4 (flux), A7 (incidents) | |
| B | A6 (RGPD, accessibilité), A8 (données) | |
| C | A5 (règles internes), A12 (environnement) | **Faire tourner Docker sur les 5 postes** |
| D | A3 (cartographie), A10 (continuité) | |
| E | A2 (organisation), A9 (indicateurs), A11 (IA) | Créer le tableau de suivi et le dépôt Git |

**Décisions collectives en fin d'étape** : périmètre retenu, stack commune (voir fichier 07 §4), format d'échange des données (voir §4 ci-dessous).

---

### Étape 1 — Diagnostic (livrable 7.1), intégrateur A
| Qui | Sous-sujet | Sortie |
|-----|-----------|--------|
| **A ★** | Risques du parcours stock → commande → livraison (INC-0217, INC-0311, RCA manquantes). **Consolide** les risques des 5 dans une matrice unique (vraisemblance × impact) et propose la priorisation | Matrice de risques, top 10, priorisation |
| B | Conformité RGPD : registre T01 à T05, consentements (INC-0726), exercice des droits, sous-traitants, **rôles RGPD de la marketplace**, transferts hors EEE | Tableau des écarts RGPD |
| C | Sécurité : habilitations (INC-0422), PII dans les logs (INC-0614), configuration. Mise en regard avec ISO 27002 ou le guide ANSSI. **Lance le contrôle automatisé** (Trivy, scan PII) | Tableau des écarts sécurité + rapport du scan |
| D | Actifs, services et dépendances critiques (A3, A4 §10). Confronter la criticité de A10 aux enjeux actuels (portail B2B en N2 alors qu'il porte la marketplace) | Cartographie des actifs critiques |
| E | Accessibilité : constats A6 §5 + **audit automatisé pa11y / axe** sur le front. Risques coûts / Green IT (A9) et risques IA (A11) | Écarts accessibilité, coûts et IA |

---

### Étape 2 — Gouvernance et architecture data (livrable 7.2), intégrateur B
| Qui | Sous-sujet | Sortie |
|-----|-----------|--------|
| A | **Besoin métier (P3)** : « fiabiliser la disponibilité affichée ». Entretien simulé avec Julien Caron et Nadia Benali, BPMN du flux stock → disponibilité → commande, 4 à 6 **exigences data vérifiables**. Code la règle **R-STK-01** (survente) | Fiche besoin + BPMN + exigences + règle SQL |
| **B ★** | Règles de gouvernance : data owners / stewards par domaine (noms A2), source de vérité par attribut (ERP / PIM / CRM), conservation, consentement. Code et **mesure R-CLI-01 / R-CLI-02 avant / après (P2)** | RACI data + résultat chiffré |
| C | Sécurité de la chaîne : classification des données, **pseudonymisation** des emails et téléphones (R-SEC-01), matrice des droits d'accès à la BI | Règles de sécurité appliquées dans la chaîne |
| D | **Architecture décisionnelle cible** (sources, ingestion, zones raw / staging / curated, qualité, sécurité, exposition, interopérabilité) + priorisation des domaines (valeur × faisabilité × coût × contraintes) | Schéma + matrice de priorisation |
| E | **Chaîne technique (P4)** : ingestion automatique d'A8, orchestration (cron ou Dagster), exécution des règles de A, B et C, restitution. Glossaire des KPI (les 3 définitions de A9 §7) | Pipeline fonctionnel + glossaire |

> E construit le « tuyau », A, B et C y branchent leurs règles : il faut fixer le format dès l'étape 0 (voir §4).

---

### Étape 3 — Preuve de surveillance (livrable 7.3), intégrateur C
| Qui | Sous-sujet | Sortie |
|-----|-----------|--------|
| A | Alertes **métier** : disponibilité obsolète (S1, `stale availability`) et échec partiel (S2, `PARTIAL_FAILURE`). Démontrer : activer le scénario, voir l'alerte, remettre à zéro | Règles d'alerte + captures |
| B | **Contrôle automatisé de conformité** : détection de PII dans les logs (S4), avec l'indicateur « nb de lignes avec PII ». Interprétation RGPD (violation ? notification ?) et proposition de masquage | Script + indicateur + analyse |
| **C ★** | **Déploie la stack** (Prometheus, Grafana, Loki) dans un `docker-compose.monitoring.yml` et y intègre les alertes des 4 autres | Stack fonctionnelle |
| D | Sondes de **disponibilité réelle** (`/ready` et non `/health`) et de **latence** (S3, SLO < 2 s, p95) | Sondes + alertes |
| E | **Fiche d'exploitation** : pour chaque alerte, qui la reçoit, quelle priorité P1 à P4, quelle action (logique ITIL). Risque de faux positifs | Fiche réflexe |

> Tâche à anticiper : C peut installer la stack dès l'étape 1 ou 2, en parallèle.

---

### Étape 4 — Continuité et résilience (livrable 7.4), intégrateur D
| Qui | Sous-sujet | Sortie |
|-----|-----------|--------|
| A | **Critères de réussite métier** : commande de référence `O-260802-003` lisible, création de commande possible, stock cohérent après reprise. Impact métier du scénario C de A10 (perte de commandes) | Critères métier |
| B | Conformité des sauvegardes : elles contiennent des DCP (chiffrement, durée de conservation), RPO de 24 h du CRM vs consentements, réversibilité du CRM SaaS | Exigences de conformité du PRA |
| C | Durcissement : secrets sortis du compose (`.env`), conteneurs non-root, puis **nouveau scan Trivy** pour montrer l'amélioration | Avant / après du scan |
| **D ★** | Criticité revue, **RTO / RPO** proposés, scénario de test, vraie sauvegarde `pg_dump` (le `backup_initial.sql` n'est qu'un seed), **exécution chronométrée** (S5 ou perte de données, puis restauration), compte rendu au format INC-0529 | Fiche de test + compte rendu |
| E | Horodatage automatique de la panne et de la reprise via la supervision (RTO mesuré, pas estimé). Recommandations : PRA de bout en bout, fréquence des tests | Timeline + recommandations |

---

### Étape 5 — Pilotage, sobriété, IA, feuille de route (livrable 7.5 + section 6), intégrateur E
| Qui | Sous-sujet | Sortie |
|-----|-----------|--------|
| A | Fiches KPI **qualité de service et qualité des données** (disponibilité, écart de stock), branchées automatiquement dans Grafana | 3 à 4 KPI automatiques |
| B | **Analyse IA-01** (classification des tickets) : données, biais, PII, dérive, faux négatifs. **Jusqu'où automatiser, où valider, critères de suspension (P9)** | Position argumentée |
| C | **Analyse IA-02** (assistant RAG) : injection de prompt, identité technique, droits des connecteurs, journalisation, transparence (AI Act art. 50). Conditions de poursuite | Position argumentée |
| D | **Feuille de route consolidée** : immédiat / 3 mois / long terme, avec pour chaque action un responsable (nom A2), un indicateur et des dépendances. Chacun lui fournit les actions de son axe. KPI de continuité (RTO mesuré, date du dernier test) | Roadmap |
| **E ★** | **Action de sobriété (P8)** : baseline du volume de logs, réduction du niveau de log + rotation, nouvelle mesure, arbitrage, extrapolation à Omniretail. KPI coût / green / accessibilité. **Assemble le tableau de bord final** | Avant / après chiffré + dashboard |

---

### Étape 6 — Dossier et soutenance (2 h)
- Chacun rédige ses contributions ; **l'intégrateur ★ harmonise** son livrable
- **Relecture croisée** : chacun relit un livrable qu'il n'a pas intégré (voir la matrice)
- **Soutenance** : chaque intégrateur présente son livrable (environ 4 min chacun = 20 min), les autres prennent les questions sur leur axe
- 2 répétitions chronométrées + simulation des questions du jury (fichier 07 §7)

---

## 4. La règle qui rend ce découpage possible : des interfaces communes

Avec 5 personnes sur chaque étape, le risque est d'obtenir 5 morceaux incompatibles. À décider **dès l'étape 0** :

| Interface | Convention proposée |
|-----------|---------------------|
| Règles de qualité data | 1 fichier SQL par règle (`rules/R-STK-01.sql`) qui renvoie `rule_id, total, violations`. E les exécute toutes et écrit dans une table `kpi_data_quality(run_at, rule_id, total, violations, taux)` |
| Alertes | Toutes dans Grafana (ou Alertmanager), nommées `[AXE] description` |
| KPI du tableau de bord | 1 fiche par KPI : nom, définition, source, fréquence, seuil, responsable |
| Risques | Un seul tableau partagé : `ID, constat, preuve (annexe), risque, référentiel, impact, vraisemblance, priorité, axe` |
| Actions de la feuille de route | Un seul tableau : `action, horizon, responsable A2, indicateur, dépendances, axe` |
| Code | Un dépôt Git, un dossier par étape (`01_diagnostic/`, `02_data/`…) |

## 5. Comparaison avec le découpage par livrable (fichier 07)

| | Par livrable (07) | Par étape (09) |
|---|---|---|
| Vision globale de chacun | Faible | **Forte** (meilleur pour les questions du jury) |
| Coordination nécessaire | Faible | **Élevée** (interfaces, intégrateurs) |
| Approfondissement technique | Fort | Moyen |
| Risque de blocage | Un lot en retard bloque le dashboard | Une étape en retard décale toute l'équipe |
| Cohérence du dossier | À travailler à la fin | Meilleure (un intégrateur par livrable) |

**Recommandation** : le découpage **par étape**, à condition de respecter les interfaces du §4 et de laisser C installer la stack de supervision en avance.
