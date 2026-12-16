# Dossier de compréhension — MSPR TPRE813 « Omniretail Connect »

> Bloc 3 RNCP 42317 (Expert en informatique et SI) : *Conduire la stratégie de mise en conformité des SI*.
> Ce dossier explique le sujet et tout le matériel fourni, puis propose un découpage du travail pour une équipe de 5.

## Comment lire ce dossier

| # | Fichier | À lire par | Contenu |
|---|---------|-----------|---------|
| 1 | [01_Comprendre_le_sujet.md](01_Comprendre_le_sujet.md) | **Tout le monde** | Le contexte, notre rôle, ce qu'on attend de nous, le format de l'épreuve |
| 2 | [02_Livrables_et_preuves_attendues.md](02_Livrables_et_preuves_attendues.md) | **Tout le monde** | Les 5 livrables, les compétences évaluées, la **checklist des démonstrations obligatoires** |
| 3 | [03_Synthese_des_annexes.md](03_Synthese_des_annexes.md) | Tout le monde (en diagonale), chacun relit les annexes de son lot | Résumé de A1 à A12 et ce qu'il faut en retenir |
| 4 | [04_Constats_croises_et_risques.md](04_Constats_croises_et_risques.md) | Tout le monde | Les problèmes recoupés entre annexes : la matière première du diagnostic |
| 5 | [05_Environnement_technique.md](05_Environnement_technique.md) | Lots 3, 4 et 5 surtout | Le package Docker, les 5 scénarios, leur lien avec les incidents réels |
| 6 | [06_Jeu_de_donnees_A8.md](06_Jeu_de_donnees_A8.md) | Lots 2 et 5 surtout | Le classeur Excel, premier profilage, anomalies détectées |
| 7 | [07_Decoupage_equipe_et_planning.md](07_Decoupage_equipe_et_planning.md) | **Tout le monde** | La répartition en 5 lots, les dépendances, le planning sur 17 h |
| 8 | [08_Referentiels_outils_glossaire.md](08_Referentiels_outils_glossaire.md) | Selon besoin | Référentiels mobilisables, outils open source, vocabulaire |
| 9 | [09_Decoupage_par_etape.md](09_Decoupage_par_etape.md) | **Tout le monde** | Alternative au fichier 07 : chaque étape découpée en 5, chacun contribue à chaque livrable |
| 10 | [10_Travaux_5.1_Diagnostic.md](10_Travaux_5.1_Diagnostic.md) | **Tout le monde** | Travaux 5.1 : couches d'analyse, choix du périmètre, répartition entre les 5 membres |

## Le sujet en 30 secondes

- **Entreprise fictive** : Omniretail Connect, distributeur omnicanal (720 salariés, 48 magasins, 2 entrepôts, e-commerce B2C, portail B2B).
- **Déclencheur** : l'ouverture d'une **marketplace B2B** qui va exposer le SI à des partenaires externes.
- **Problème** : plein de petits dysfonctionnements (stocks faux, doublons clients, logs avec données perso, comptes non revus, restauration trop lente, coûts qui grimpent, IA sans cadre…) qui, cumulés, rendent le lancement risqué.
- **Notre rôle** : une équipe intégrée à la DSI (sous la Responsable Gouvernance SI, Élodie Roussel), chargée de **remettre sous contrôle** le périmètre *client → commande → stock → livraison → SAV*.
- **Ce qu'on rend** : un dossier en 5 parties (diagnostic, gouvernance/architecture data, preuve de surveillance, test de reprise, tableau de bord + feuille de route), **avec des démonstrations concrètes**, pas seulement des recommandations.
- **Épreuve** : 17 h de préparation en équipe, puis **20 min de soutenance + 30 min de questions** devant un jury de 2 professionnels.

## Le point le plus important

Le sujet insiste à chaque section : **« la direction ne veut pas valider sur le papier »**. Il y a **au moins 7 choses à faire réellement tourner et à mesurer** (voir la checklist du fichier 02). C'est ce qui fera la différence à l'oral.

## Fichiers sources (pour mémoire)

```
BLOC1/
├── 2026-2027 I1 EISI — Sujet MSPR TPRE813.pdf      ← le cahier des charges (10 pages)
├── A8 Jeu de données Omniretail Connect.xlsx         ← données à analyser (2 050 lignes)
├── Annexes/                                          ← A1 à A12 (PDF)
├── omniretail-mspr-bloc 3 -environnement/            ← package Docker (API, BDD, worker, scénarios)
└── Documentation/                                    ← ce dossier
```

> Ce dossier a été rédigé avec l'aide d'une IA générative à partir des documents fournis. Le sujet demande de signaler les usages significatifs d'IA dans le livrable final : pensez-y.
