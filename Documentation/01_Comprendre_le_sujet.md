# 01 — Comprendre le sujet

## 1. Ce qu'est cette MSPR

Une MSPR (Mise en Situation Professionnelle Reconstituée) simule une mission en entreprise. On joue le rôle d'une équipe de consultants internes et on est évalués sur notre capacité à **analyser, décider, réaliser et justifier**.

| Élément | Valeur |
|--------|--------|
| Certification | RNCP 42317, niveau 7, *Expert en informatique et système d'information* |
| Bloc | **Bloc 3 : Conduire la stratégie de mise en conformité des SI** |
| Code | TPRE813 |
| Préparation | **17 heures** en équipe de 4 (5 si la constitution des groupes l'impose) |
| Soutenance | **50 min** = 20 min de présentation + 30 min d'entretien collectif |
| Jury | 2 professionnels du domaine qui ne nous connaissent pas |
| Support | Présentation (slides) + dossier |

## 2. Le contexte de l'entreprise

**Omniretail Connect** est une ETI française (siège à Nantes) qui vend des équipements connectés pour la maison et le bureau.

- 720 collaborateurs, 48 magasins, 2 entrepôts (Angers, Dijon), centre de relation client (Tours)
- Canaux : magasins, e-commerce B2C, portail B2B, relation client
- SI hétérogène : ERP historique chez un prestataire, CRM SaaS, e-commerce en cloud public, portail B2B maison, WMS, PIM partiel, plateforme BI, Microsoft 365
- DSI de **22 personnes**, ce qui contraint le réalisme de nos propositions

**Programme « Omniretail 2027 »** : faire évoluer le SI progressivement, sans refonte. Projet phare : **ouvrir une marketplace B2B** à des partenaires externes.

## 3. Le problème posé

Aucun incident majeur, mais une **accumulation de signaux faibles** :

1. Écarts de stock : des commandes acceptées sur des produits indisponibles
2. Doublons et incohérences entre référentiels clients, produits et comptes B2B
3. Règles de conservation des données et des logs appliquées de façon hétérogène
4. Habilitations anciennes jamais revues
5. Supervision technique incapable de relier un incident à un impact métier
6. Tests de restauration non systématiques
7. Coûts de stockage, de logs et de cloud en hausse sans indicateurs partagés
8. Deux expérimentations d'IA sans cadre (données, transparence, contrôle humain, impact environnemental)
9. Points RGPD et accessibilité soulevés par la DPO

La DSI demande donc une **revue structurée du périmètre « client → commande → stock → livraison → SAV »** avant l'ouverture de la marketplace.

## 4. Notre positionnement

```
Marc Le Gall (DSI)  ──────────────  sponsor de la mission
        │
Élodie Roussel  ──────────────────  notre responsable directe
(Resp. Gouvernance SI, Sécurité & Conformité technique)
        │
   NOTRE ÉQUIPE  ── travaille avec : Digital, B2B, Supply Chain, Commercial,
                                     Data/BI, Juridique/DPO, responsables techniques
```

**Ce qu'on fait :**
- Se concentrer sur ce qui peut **réellement fragiliser le lancement** de la marketplace
- Choisir librement méthode, outils, architecture et ordre de traitement
- **Justifier chaque choix**, ses limites et les arbitrages retenus

**Ce qu'on ne fait pas :**
- Refaire le SI
- Traiter tous les sujets
- Mener un audit exhaustif
- Proposer un programme de transformation globale

## 5. Les 7 questions auxquelles la DSI doit pouvoir répondre à la fin

C'est le fil rouge de la soutenance : chaque partie de notre dossier doit répondre à au moins une de ces questions.

| # | Question | Livrable qui y répond |
|---|----------|----------------------|
| Q1 | Où se situent les risques et écarts **réellement prioritaires** ? | 7.1 Diagnostic |
| Q2 | Quelles mesures engager **en premier** ? | 7.1 + 7.5 Feuille de route |
| Q3 | Comment mieux **gouverner les données critiques** ? | 7.2 Gouvernance |
| Q4 | Quelle **architecture décisionnelle** pour piloter le périmètre ? | 7.2 Architecture |
| Q5 | Comment vérifier la **continuité des services essentiels** ? | 7.4 Continuité |
| Q6 | Quels **indicateurs** pour suivre les progrès ? | 7.5 Tableau de bord |
| Q7 | Quelles mesures de **sobriété et de gouvernance IA** ? | 7.5 + section 6 |

## 6. Les contraintes de réalisation

- **Open source à privilégier** (budget). Un outil payant reste possible s'il est déjà accessible, mais il ne doit pas faire partie de la mise en œuvre présentée dans les livrables.
- Les choix techniques sont jugés sur leur **pertinence**, pas sur leur popularité.
- **Émulation autorisée** pour ce qui est impossible à reproduire, à condition de **la signaler et d'en préciser les limites**.
- **IA générative autorisée**, mais :
  - les usages significatifs doivent être **signalés dans le dossier** ;
  - le jury peut demander à n'importe qui d'**expliquer, justifier ou reproduire** n'importe quel élément sans l'outil.
- Trajectoire **réaliste pour une DSI de 22 personnes**, avec des **premiers résultats rapides**.

## 7. Les pièges à éviter

| Piège | Pourquoi c'est pénalisant |
|-------|---------------------------|
| Empiler des constats | Le sujet exige que chaque écart soit **relié à un risque, une exigence ou un impact métier** |
| Rendre uniquement des recommandations | Chaque livrable 7.2 à 7.5 demande une **preuve qui tourne** |
| Viser l'exhaustivité | On doit **choisir une profondeur et l'expliquer** |
| Une charte IA générique | La direction veut savoir **à quelles conditions** chaque pilote peut continuer |
| Un tableau de bord rempli à la main | Explicitement refusé : une partie doit être **alimentée automatiquement** |
| Prendre les annexes pour argent comptant | Elles sont **volontairement incomplètes ou contradictoires** et doivent être recoupées |
| Conclure trop vite sur un écart de données | A8 prévient : un écart peut venir de la **temporalité ou du périmètre**, pas forcément d'une erreur |
| Chacun ne connaît que sa partie | Le jury interroge **collectivement** sur tout |

## 8. Les 10 compétences évaluées (résumé)

| Code | En clair | Livrable |
|------|----------|----------|
| EISI3.1 | Mener un audit de sécurité (organisationnel et technique), prioriser les vulnérabilités | 7.1 |
| EISI3.2 | Déployer des solutions de protection et de surveillance | 7.3 |
| EISI3.3 | Appliquer RGPD, cybersécurité et accessibilité, avec des outils automatisés de conformité | 7.1, 7.3 |
| EISI3.4 | Contrôler les PCA/PRA : tests, indicateurs, restauration | 7.4 |
| EISI3.5 | Gouvernance des données : qualité, traçabilité, souveraineté | 7.2 |
| EISI3.6 | Stratégie data : usages, valeur, priorisation des domaines | 7.2 |
| EISI3.7 | Architecture décisionnelle (BI, DWH, data lake, interopérabilité, orchestration, sécurité) | 7.2 |
| EISI3.8 | Business analysis : entretiens, modélisation de processus, exigences data | 7.2 |
| EISI3.9 | KPI de performance, coût et expérience utilisateur (ITIL, Lean IT, accessibilité) | 7.5 |
| EISI3.10 | Green IT et éthique de l'IA | 7.5, section 6 |
