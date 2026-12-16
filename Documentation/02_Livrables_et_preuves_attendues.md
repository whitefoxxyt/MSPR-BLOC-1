# 02 — Livrables et preuves attendues

Le dossier final s'organise autour de **5 ensembles**. Ce peuvent être 5 documents ou un seul, mais chacun doit être **facilement identifiable** et retrouvable pendant la soutenance.

---

## Checklist des démonstrations obligatoires

C'est la liste la plus importante du dossier. Tout ce qui suit doit **réellement fonctionner** et produire un **résultat mesuré** :

| # | Preuve exigée | Section du sujet | Livrable |
|---|---------------|------------------|----------|
| ☐ P1 | Au moins **un contrôle automatisé de conformité ou de configuration**, avec un résultat **interprété dans le contexte Omniretail** | 5.1 / 7.3 | 7.1 + 7.3 |
| ☐ P2 | Au moins **une règle de gouvernance appliquée** aux données, avec un **effet vérifié par une mesure** (avant / après) | 5.2 | 7.2 |
| ☐ P3 | Au moins **un besoin métier formalisé** : analyse, représentation du processus ou flux, **exigences data vérifiables** | 5.2 | 7.2 |
| ☐ P4 | Une **chaîne data minimale** : alimentation ou transformation **automatique**, puis **contrôle qualité mesurable**, puis **restitution** | 5.3 | 7.2 |
| ☐ P5 | Un **dispositif de surveillance ou de protection** automatisé qui produit un **signal exploitable** (alerte, statut, écart…), **démontré en provoquant la situation** | 5.4 | 7.3 |
| ☐ P6 | Un **test de reprise réellement exécuté** (restauration, redémarrage, bascule…), avec critères de réussite, écarts et corrections | 5.5 | 7.4 |
| ☐ P7 | Un **tableau de bord dont une partie se met à jour automatiquement** | 5.6 | 7.5 |
| ☐ P8 | Une **action de sobriété** : mesure de référence, action, **nouvelle mesure**, arbitrage coût / performance / qualité / environnement | 6 | 7.5 |
| ☐ P9 | Pour au moins **un cas d'IA** : jusqu'où automatiser, où la validation humaine reste nécessaire, contrôles à suivre dans le temps | 6 | 7.5 |

> Les preuves peuvent se combiner. Par exemple, la chaîne data (P4) peut porter la règle de gouvernance (P2) et alimenter le tableau de bord (P7), et la supervision (P5) peut fournir les métriques de disponibilité du tableau de bord.

---

## 7.1 Diagnostic de mise sous contrôle du périmètre
**Compétences : EISI3.1, EISI3.3**

**Contenu attendu :**
- Le **périmètre réellement étudié**, et pourquoi cette profondeur
- Les **actifs, services, données et dépendances** les plus sensibles
- Les **principaux risques et écarts**, chacun relié à un risque, une exigence ou un impact métier
- Le **croisement organisationnel et technique** (règles A5 / incidents A7 / cartographie A3-A4 / données A8 / environnement A12)
- La **mise en regard avec des référentiels** choisis (ISO 27001/27002, EBIOS RM, guide d'hygiène ANSSI, RGPD, RGAA…)
- La vérification des exigences **RGPD, cybersécurité et accessibilité**
- La **hiérarchisation** des actions, en expliquant pourquoi certaines passent avant d'autres
- Le résultat d'au moins **un contrôle automatisé** (P1)

**Formes concrètes possibles** : cartographie des actifs critiques, matrice de risques (vraisemblance × impact), tableau écart / référentiel / risque / priorité, synthèse de conformité.

---

## 7.2 Gouvernance et architecture de la donnée
**Compétences : EISI3.5, EISI3.6, EISI3.7, EISI3.8**

### a) Règles opérationnelles (le quotidien)
Qualité, traçabilité, **responsabilités** (data owner, data steward), droits d'accès, conservation, maîtrise des **sources de référence** (qui fait foi entre ERP, PIM et CRM ?), localisation.

### b) Trajectoire stratégique
Quels **domaines de données** traiter en priorité (client, produit, commande, stock), pour quels usages, selon quels critères : **valeur métier, faisabilité, coût, contraintes réglementaires et éthiques**.

### c) Besoin métier analysé (P3)
- Partir des interlocuteurs, processus et flux décrits dans les annexes (A2, A4)
- Expliquer **comment** on l'a analysé (entretien simulé, atelier, analyse documentaire…)
- **Représenter** le processus ou le flux (BPMN, diagramme de flux…)
- Traduire en **exigences data vérifiables**, par exemple : « l'écart entre stock WMS et stock affiché doit être < 1 % des SKU, mesuré toutes les 15 min »

### d) Architecture décisionnelle
Le schéma doit faire apparaître : **sources, ingestion / orchestration, zones de stockage, contrôles qualité, sécurité, exposition pour l'analyse, interopérabilité**.

### e) Chaîne data minimale (P4)
Alimentation ou transformation **automatique**, puis **contrôle qualité mesurable**, puis **restitution**. Pas une plateforme industrielle, mais une **preuve crédible**. Aucune technologie imposée.

---

## 7.3 Preuve opérationnelle de protection ou de surveillance
**Compétences : EISI3.2, EISI3.3**

> « C'est elle qui permettra de convaincre la DSI. »

- Choisir **un point de contrôle prioritaire** et le justifier
- Déployer un dispositif : supervision, collecte d'événements, contrôle d'accès, contrôle automatisé ou détection d'anomalies
- Sur l'**environnement fourni** (Docker) ou une émulation justifiée
- Il doit **détecter ou contrôler automatiquement** et produire un **signal utilisable par l'exploitation**
- **Provoquer la situation** pour montrer que ça marche (les scénarios S1 à S5 servent à ça)
- Expliquer **ce qu'on ferait de ce signal en exploitation** : qui le reçoit, quel seuil, quelle procédure, quel lien avec ITIL
- Inclure **au moins un contrôle automatisé de conformité ou de configuration** (P1)

---

## 7.4 Démonstration de continuité et de résilience
**Compétences : EISI3.4**

Sur **un** service ou composant :
1. Pourquoi ce service ? Quel **niveau de criticité** ? (confronter au classement A10, qui est peut-être obsolète)
2. **Objectifs de reprise** proposés (RTO / RPO)
3. **Scénario de test**
4. **Critères de réussite**, techniques **et** métier
5. **Exécution réelle** du test (restauration, redémarrage, bascule, reprise contrôlée)
6. **Résultat documenté**, y compris les écarts, qui sont une bonne chose à montrer
7. **Recommandations réalistes**

> L'émulation est admise si reproduire tout le service serait disproportionné, en expliquant ses limites.

---

## 7.5 Dispositif de pilotage et feuille de route
**Compétences : EISI3.9, EISI3.10**

### Tableau de bord resserré (P7)
Peu d'indicateurs, mais couvrant les **6 dimensions** :

| Dimension | Exemple d'indicateur | Source possible (automatique) |
|-----------|----------------------|-------------------------------|
| Qualité de service / disponibilité | Disponibilité de `/ready`, latence p95 | Supervision (P5) |
| Sécurité / conformité | Nb de logs contenant des données personnelles, comptes externes non revus | Contrôle automatisé (P1) |
| Qualité des données | % d'écart stock WMS / affiché, % de doublons clients | Chaîne data (P4) |
| Coût | Volume de logs × coût unitaire, coût par commande | Mesure (P8) + A9 |
| Soutenabilité environnementale | Go de logs stockés, heures d'environnements allumés | Action sobriété (P8) |
| Expérience utilisateur / accessibilité | Score d'accessibilité automatisé, temps de réponse ressenti | Outil d'audit (axe, pa11y, Lighthouse) |

Inspiration **ITIL** (niveaux de service, incidents, délais) et **Lean IT** (valeur, gaspillage, amélioration continue).

### Feuille de route
Trois horizons : **immédiat**, **3 mois**, **plus long terme**. Pour **chaque action** : **responsable** (nom tiré de A2), **indicateur de suivi**, **dépendances**.

### Doit aussi faire apparaître
- La **mesure d'impact environnemental** retenue
- L'**effet de l'action de sobriété** réellement testée (P8)
- Les **conditions de poursuite des usages d'IA** (IA-01 et IA-02)
- La **place du contrôle humain** et les points à surveiller (P9)

---

## Section 6 du sujet : sobriété numérique et IA (transversal)

### Sobriété (P8)
1. Identifier un impact **mesurable** : stockage, conservation des logs, ressources consommées, traitements BI, volumétrie…
2. Établir un **point de référence**
3. Mettre en œuvre une **action simple**
4. **Mesurer ce qu'elle change**
5. Expliquer l'**arbitrage** entre coût, performance, qualité de service et impact environnemental

### IA (P9)
Pour IA-01 (classification de tickets) et IA-02 (assistant de rédaction RAG), analyser : qualité et origine des données, **biais**, **transparence**, **contrôle humain**, **sécurité** (injection de prompt !), **conformité** (RGPD, AI Act), **soutenabilité**.
Pas de charte générique. On attend une **position argumentée par cas d'usage**.

---

## La soutenance (20 min + 30 min)

Suggestion de déroulé pour 20 min à 5 :

| Temps | Contenu | Qui |
|-------|---------|-----|
| 2 min | Contexte, mandat, notre démarche et le périmètre retenu | Lot 1 |
| 4 min | Diagnostic : top risques, priorisation, contrôle automatisé | Lot 1 |
| 4 min | Gouvernance data, besoin métier, architecture, démo de la chaîne | Lot 2 |
| 3 min | Démo de surveillance (scénario provoqué, puis alerte) | Lot 3 |
| 3 min | Test de reprise : RTO mesuré, écarts | Lot 4 |
| 3 min | Tableau de bord, sobriété, IA, feuille de route | Lot 5 |
| 1 min | Conclusion : réponses aux 7 questions de la DSI | Lot 1 |

> Préparer des **captures ou une vidéo de secours** pour chaque démo, au cas où Docker refuse de démarrer le jour J.
