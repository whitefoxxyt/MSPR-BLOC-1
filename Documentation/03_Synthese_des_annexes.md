# 03 — Synthèse des annexes A1 à A12

> Les annexes sont présentées comme des **documents de travail** : informations incomplètes, pratiques hétérogènes, constats à recouper. Les lire de manière critique.
> Les fichiers PDF sont numérotés de 1 à 12 dans le dossier `Annexes/`, mais cette numérotation **ne correspond pas** aux codes A1 à A12. Utiliser le code A.

| Annexe | Fichier | Thème | Lots concernés |
|--------|---------|-------|----------------|
| A1 | `6_A1 …` | Entreprise, organigramme | Tous |
| A2 | `8_A2 …` | DSI et parties prenantes | Tous (responsables de la feuille de route) |
| A3 | `10_A3 …` | Cartographie applicative | 1, 2, 4 |
| A4 | `5_A4 …` | Flux omnicanaux | 1, 2, 3 |
| A5 | `1_A5 …` | Règles internes | 1, 3, 4, 5 |
| A6 | `2_A6 …` | RGPD et accessibilité | 1, 5 |
| A7 | `11_A7 …` | Incidents et logs | 1, 3, 4 |
| A8 | `9_A8 …` + `.xlsx` | Jeu de données | 2, 5 |
| A9 | `4_A9 …` | Indicateurs, coûts, satisfaction | 5, 1 |
| A10 | `12_A10 …` | Continuité, criticité, tests | 4 |
| A11 | `7_A11 …` | IA en expérimentation | 5 |
| A12 | `3_A12 …` | Environnement technique | 3, 4, 2 |

---

## A1 — Présentation de l'entreprise

- ETI, 720 personnes, siège à Nantes ; entrepôts à **Angers** (Ouest) et **Dijon** (Est) ; relation client à **Tours** ; 48 magasins répartis en 5 régions
- Vend en B2C (magasin, web) et en B2B (portail, catalogues négociés, commandes récurrentes)
- Promesse : **expérience cohérente quel que soit le canal**
- **Omniretail 2027** : évolution progressive, pas de refonte (« conserver ce qui fonctionne, corriger les points fragiles »)
- **Chaîne métier de référence** : catalogue → disponibilité → commande → paiement ou validation B2B → allocation du stock → préparation → retrait ou expédition → livraison → facturation → SAV ou retour → reporting

**Organigramme :**
| Direction | Responsable |
|-----------|-------------|
| Direction générale | Hélène Marzin |
| Commerciale & réseau magasins | Claire Delorme |
| Digitale & expérience client | Nadia Benali |
| Supply chain & logistique | Julien Caron |
| B2B & partenariats | Isabelle Perrin |
| Administrative & financière | Sophie Nguyen |
| Juridique, conformité & DPO | Claire Tavernier |
| DSI | Marc Le Gall |

---

## A2 — Organisation de la DSI et parties prenantes

**DSI de 22 personnes**, plus des prestataires (exploitation, cyber, hébergement, TMA).

| Pôle | Responsable | Effectif | Utile pour |
|------|-------------|----------|-----------|
| Direction DSI | **Marc Le Gall** | – | Sponsor, arbitrage |
| Gouvernance SI, Sécurité & Conformité technique | **Élodie Roussel** | 3 | **Notre responsable** : risques, audits, continuité, lien avec la DPO |
| Infrastructures, Cloud & Exploitation | Antoine Kerbrat | 6 | Supervision, sauvegardes, reprise, coûts techniques |
| Applications & Intégration | Romain Vasseur | 6 | Flux, API, habilitations applicatives, dette technique |
| Data, BI & Qualité des données | Leila Martin | 4 | Qualité, lineage, référentiels, architecture BI, KPI |
| Support & Environnements magasins | Nicolas Hervieu | 3 | Incidents terrain, outils magasin |

**Parties prenantes hors DSI et leurs attentes :**
| Personne | Attente principale | Tension à noter |
|----------|-------------------|-----------------|
| Claire Tavernier (DPO) | Conservation, droits, traçabilité, transferts | **Ne valide pas une architecture**, donne un avis de conformité |
| Nadia Benali (Digital) | Fluidité, disponibilité, moins d'abandons | Veut aller vite, parfois **en tension avec la conformité** |
| Julien Caron (Supply Chain) | Fiabilité des stocks, synchronisation | Les décalages ont un impact direct sur les commandes |
| Claire Delorme (Commercial) | Outils magasin dispo, prix et stock cohérents | **Peu de temps** pour les contrôles manuels |
| Isabelle Perrin (B2B) | Portail fiable, données de compte | La marketplace impose de clarifier données, accès et SLA |
| Thomas Millot (Relation client) | Vue client fiable, historique | Plusieurs outils avec des fraîcheurs différentes |
| Sophie Nguyen (DAF) | Maîtrise des coûts cloud et SaaS | Veut **peu de tableaux de bord** |

**Interlocuteurs recommandés par thème** (à réutiliser dans la feuille de route) :
- Risques et conformité : Roussel, Tavernier, Kerbrat
- Données : Martin, Benali, Perrin, Caron, Millot
- Continuité : Kerbrat, Vasseur, Caron
- Architecture BI et KPI : Martin, Nguyen, Le Gall
- Accessibilité et UX : Benali, Delorme, Millot

---

## A3 — Cartographie applicative

| Application | Hébergement | Points d'attention |
|-------------|-------------|--------------------|
| **ERP historique** | Prestataire, hors cloud | Évolution lente, interfaces anciennes, **référentiel produit redondant avec le PIM** |
| **CRM SaaS** | SaaS | **Doublons**, synchronisations différées, **consentements incohérents** |
| **E-commerce B2C** | Cloud public | Dépend des flux prix, stock et catalogue ; **coûts cloud en hausse** ; supervision métier faible |
| **Portail B2B** | Infra historique | **Dette technique**, temps de réponse variables, futur socle de la marketplace |
| Marketing automation | SaaS | Dépend des consentements, conservation à clarifier |
| Outils magasins / POS | Local + central | Connectivité variable, synchronisation différée |
| PIM | SaaS | Déploiement incomplet, qualité variable, **médias volumineux** |
| **WMS** | Central + prestataire | **Criticité élevée**, corrections manuelles |
| Ticketing / SAV | SaaS | Catégories hétérogènes, difficile à relier à une cause technique |
| Data / BI | DWH historique | **KPI non homogènes, lineage incomplet**, extractions ponctuelles |
| Supervision | Interne + externe partielle | Vision **technique**, pas métier ; conservation des logs hétérogène |
| Microsoft 365 | SaaS | Accès, partage externe |

**Intégration** : API REST, connecteurs SaaS, batchs, fichiers CSV et XML, scripts historiques, ressaisies manuelles. **Aucun standard unique**, donc gestion des erreurs, journalisation et reprise hétérogènes.

**Dépendances clés :**
- Produit : ERP ↔ PIM → canaux
- Client : canaux ↔ CRM (+ ERP pour la facturation B2B)
- Commande : canaux → ERP + logistique
- Livraison : WMS → transporteurs → canaux et relation client
- SAV : ticketing ↔ CRM + consultations multiples
- Pilotage : tout → Data / BI

**Constats DSI déjà connus** : données de référence dans plusieurs applications, sens de responsabilité ERP/PIM/CRM non formalisé, batchs sur des flux quasi temps réel, documentation obsolète, logs sans doctrine, **comptes de service non revus**, la marketplace va ajouter des échanges externes.

---

## A4 — Flux du périmètre omnicanal

7 flux décrits, chacun avec ses points d'attention :

| Flux | Problème principal |
|------|--------------------|
| Produit / catalogue / prix | **Plusieurs sources de vérité** selon l'attribut ; règles B2C et B2B différentes |
| Client / compte | **Doublons**, fraîcheur variable, consentements à recouper |
| Commande | **Commandes validées avant mise à jour du stock** ; **pas d'identifiant transversal unique** ; erreurs gérées différemment selon le canal |
| Stock / allocation | Écarts stock physique / affiché, réservations non libérées, retours tardifs |
| Préparation / livraison | Statuts transporteurs hétérogènes, retard entre le physique et le SI |
| SAV / retours | Données dupliquées CRM / ticketing, motifs trop génériques |
| Data / BI | Définitions divergentes, lineage incomplet, contrôles qualité inégaux |
| Supervision / logs | La DSI **ne voit pas** : l'échec fonctionnel d'une commande, la cohérence du stock, le retard d'un flux, la fraîcheur d'une donnée, le lien entre incident technique et impact client |

> La marketplace **n'existe pas encore** dans les flux. C'est une **contrainte future** à intégrer (sécurité, intégration, gouvernance, supervision).

**Section 10, dépendances critiques** : bonne base pour identifier les actifs sensibles du diagnostic.

---

## A5 — Règles internes

| Domaine | Règle | Écart reconnu par la DSI |
|---------|-------|--------------------------|
| Habilitations | Besoin identifié, moindre privilège, validation du manager | Revue de droits seulement sur demande ; **comptes secondaires** laissés aux responsables applicatifs ; **comptes techniques non inventoriés** ; revue annuelle « recommandée » sans calendrier |
| Logs | Doivent permettre analyse, traçabilité, preuve | Durées : **e-commerce 90 j, B2B 30 j, infra 30 j à 6 mois**, SaaS selon contrat ; **pas de politique unique** ; « éviter les données perso dans les logs » **non contrôlé automatiquement** |
| Conservation des données | Selon finalité et obligations | Durées exactes **non transcrites** dans les applis ; **copies techniques** au-delà de la durée prévue |
| Sauvegardes | ERP quotidienne + externalisée ; WMS quotidienne + réplication ; B2B quotidienne + hebdo complète ; SaaS selon éditeur | **Tests de restauration non systématiques** |
| Continuité | 3 niveaux (critique, importante, standard) | Classification **non revue depuis l'omnicanal** ; **pas de PRA de bout en bout** |
| Incidents | P1 à P4 | **RCA non systématique** |
| Green IT | Sensibilisation (environnements inutiles, conservation, médias, extinction) | **Pas de politique formelle** |

> A5 est le **référentiel interne** contre lequel on mesure les écarts observés dans A7, A8 et A12.

---

## A6 — Conformité RGPD, sous-traitance, accessibilité

**Registre des traitements (extrait)** et points signalés par la DPO :

| Réf | Traitement | Point DPO |
|-----|-----------|-----------|
| T01 | Commandes B2C | **Archivage intermédiaire** insuffisamment décrit |
| T02 | Comptes et commandes B2B | **Accès trop larges** aux fiches de compte |
| T03 | Relation client / SAV | **Texte libre** contenant des données non nécessaires |
| T04 | Marketing | **Consentements incohérents** entre outils |
| T05 | BI | **Pseudonymisation / agrégation** non formalisées |

**Sous-traitants** : cloud e-commerce, paiement, SaaS, transporteurs, TMA, supervision, cabinet cyber. Les clauses (sécurité, localisation, réversibilité) ne sont **pas regroupées dans une matrice unique**.
**Marketplace** : la DPO veut formaliser les rôles responsable de traitement / sous-traitant, les responsabilités en cas d'incident, les échanges, la conservation, les **transferts hors EEE** et l'exercice des droits.

**Exercice des droits** : difficile à cause des doublons, des archives difficiles à localiser et des extractions copiées.

**Accessibilité :**
- E-commerce : textes alternatifs manquants, **information portée par la couleur seule**, navigation clavier, libellés de liens peu explicites
- Portail B2B : ordre de tabulation, **labels non associés**, messages d'erreur, **contrastes**
- Outils internes : jamais audités
- **Aucun référentiel commun ni contrôle avant mise en production**, alors que le RGAA et l'European Accessibility Act sont applicables à l'e-commerce

---

## A7 — Incidents et extraits de journaux

**C'est l'annexe la plus riche pour le diagnostic.** 7 incidents :

| ID | Date | Incident | Cause apparente | Leçon |
|----|------|----------|-----------------|-------|
| **INC-0217** | 17/02 | **41 commandes confirmées sans stock** (2 h 16) | Batch `inventory-sync` en **PARTIAL_FAILURE** (27 rejets), `retry_policy=NONE`, **aucune alerte** ; détecté par une **réclamation client** | Supervision technique sans contrôle métier ; pas de relance automatique |
| **INC-0311** | 11/03 | Portail B2B lent (> 8 s, 1 h 40) | Base saturée (94 connexions / seuil 80), requête longue `QRY-ORDERS-07` | **Healthcheck UP pendant l'incident** ; aucun seuil de temps de réponse métier ; détecté par un commercial |
| **INC-0422** | 22/04 | Compte prestataire **admin B2B** actif 4 mois après la fin du contrat | Pas de rapprochement automatique avec les dates de fin de contrat | Revue des habilitations défaillante ; aucun rapprochement avec les fins de contrat ; d'autres comptes externes restent à vérifier |
| **INC-0529** | 29/05 | Test de restauration B2B : **6 h 35 pour un objectif de 4 h** | Procédure obsolète, paramètres manquants, dépendance au prestataire | PRA non maintenu |
| **INC-0614** | 14/06 | **Données personnelles en clair dans les logs** de l'API SAV (email, téléphone, message) | Masquage non activé ; 90 j de conservation ; accès prestataire | Violation potentielle du RGPD ; correctif **pas encore déployé** |
| **INC-0726** | 26/07 | Clients en **opposition marketing** encore « actifs » dans l'outil marketing | Export CRM : 316 rejets (`MISSING_EXTERNAL_ID`), import marketing « succès » | Pas de réconciliation bout en bout ; risque RGPD (prospection sans consentement) |
| **INC-0819** | 19/08 | Saturation du stockage des logs (68 → **214 Go/jour**) | Niveau de trace détaillé activé pendant une campagne | Coût, sobriété, et purge forcée (perte de preuves ?) |

**Points communs à souligner** (le sujet demande de distinguer symptôme, cause probable et cause démontrée) :
- **Un traitement « terminé » n'est pas un traitement « réussi »** (INC-0217, INC-0726)
- **Disponible ≠ fonctionnel** (INC-0311)
- **Détection par les métiers ou les clients, pas par la DSI** (0217, 0311)
- **RCA rarement finalisée** (tableau de synthèse §8)

---

## A8 — Jeu de données et qualité

Voir le fichier [06_Jeu_de_donnees_A8.md](06_Jeu_de_donnees_A8.md) pour le détail.
- Classeur de 5 onglets : CLIENTS (300), PRODUITS (150), COMMANDES (1 000), STOCKS (600), DICTIONNAIRE (41 champs)
- **Volontairement « sale »**, mais attention : « certains écarts peuvent traduire une différence de temporalité, de périmètre ou de règle métier »
- Le dictionnaire **n'est pas un référentiel de règles de qualité** : c'est à nous de les écrire

---

## A9 — Indicateurs d'exploitation, coûts, satisfaction

**Disponibilité :**
| Service | Dispo (avril à août) | Remarque |
|---------|----------------------|----------|
| E-commerce | 99,88 à 99,95 % | Page produit : 1,6 s en moyenne, **p95 à 4,8 s en campagne** (cible < 2 s) |
| Portail B2B | 99,72 à 99,86 % | Tendance **à la baisse** ; > 8 s en incident |
| WMS | 99,96 % | Mais **7 incidents de synchronisation** sur 6 mois |

**Support (6 mois)** : 468 tickets SI (P1 : 4, P2 : 51, P3 : 219, P4 : 194). MTTR : P1 2 h 42, P2 7 h 18. Les délais ne distinguent pas les temps d'attente.

**Qualité des données :**
- Doublons clients : 1,8 à 2,6 % (selon la méthode)
- Clients facturés sans identifiant ERP : 0,7 %
- Produits avec attributs PIM incomplets : 6,4 % ; divergence ERP / PIM : 4,1 %
- Écart stock WMS / e-commerce : **0,9 %** (pic à 3,8 %)
- Écarts de consentement : **non mesurés**

**Satisfaction :** client 4,32/5, mais **2,71/5 en cas d'anomalie de stock**. Satisfaction des magasins sur l'info stock : 3,2/5.

**Coûts mensuels :**
| Poste | €/mois | Évolution sur 12 mois |
|-------|--------|-----------------------|
| E-commerce cloud (total) | 49 300 | +18 % |
| dont logs / observabilité | 4 700 | **+34 %** |
| dont stockage médias | 6 400 | **+27 %** |
| Data / BI | 19 200 | +16 % |
| CRM | 18 700 | |
| Marketing automation | 9 600 | |
| Ticketing | 6 800 | |

**Green IT, gisements identifiés :**
- 3 environnements de test **allumés 24 h/24**
- Index de logs à **90 j sans justification**
- Médias en **multiples variantes**
- Traitements BI nocturnes en **recalcul complet** au lieu d'un incrémental

**KPI non harmonisés** : « disponibilité produit », « annulation », « délai SAV » ont **3 définitions** différentes selon la direction. C'est une excellente matière pour la gouvernance (glossaire métier).

---

## A10 — Continuité, criticité, tests de reprise

| Service | Criticité actuelle | RTO | RPO | Dernier test |
|---------|-------------------|-----|-----|--------------|
| ERP | N1 Critique | 8 h | 24 h | 12/02/2026 : **5 h 22** ✅ (un batch n'a pas redémarré) |
| WMS | N1 Critique | 4 h | 1 h | 18/04/2026 : **2 h 48** technique, **3 h 37** métier ✅ |
| E-commerce B2C | N1 Critique | 2 h | 15 min | ? (non mentionné) |
| **Portail B2B** | **N2** Important | 4 h | 4 h | 29/05/2026 : **6 h 35** ❌ |
| CRM | N2 | 8 h | 24 h | **Jamais testé** (confiance dans l'éditeur) |
| Ticketing / SAV | N2 | 8 h | 24 h | ? |
| Data / BI | N2 | 24 h | 24 h | Non tracé récemment |
| PIM | N3 | 24 h | 24 h | ? |
| POS | N1 (réseau) | Variable | Variable | ? |

**Remarques clés :**
- Le classement du **portail B2B date d'avant la croissance du B2B**. Avec la marketplace, il devrait sans doute passer en **N1**.
- Le **RPO de 24 h du CRM** est-il compatible avec les consentements RGPD et le SAV ?
- Le RTO de l'e-commerce (2 h) dépend d'autres services (identité, catalogue, paiement, stock) dont les RTO sont plus longs. **Incohérence de dépendances** à montrer.

**4 scénarios métier** : A (WMS indisponible en pic), B (portail B2B indisponible), C (perte ou corruption des commandes), D (SaaS critique indisponible).

**Travail attendu (§8)** : un service, justifier, confronter la criticité, objectifs, scénario, **exécuter**, critères techniques **et métier**, écarts, actions. **Pas de catastrophe à l'échelle de tout le SI.**

---

## A11 — Usages de l'IA en expérimentation

Deux pilotes reposant sur des services tiers, **sans registre IA commun**.

### IA-01 : classification automatique des tickets SAV
- Propose catégorie, priorité, équipe ; **validé par un agent** aujourd'hui
- Données : texte libre (**données perso non nécessaires**), canal, historique, n° de commande…
- Problèmes : **faux négatifs sur l'urgence**, priorité gonflée par les **formulations insistantes**, **dérive** quand le vocabulaire change, **non testé contre la manipulation**, **pas de retour arrière manuel formalisé**, **versions non tracées**
- Décisions ouvertes : niveau d'automatisation, validation renforcée, exclusions, indicateurs de dérive, critères de suspension, responsabilités

### IA-02 : assistant de rédaction (RAG + connecteurs)
- Brouillon de réponse depuis le ticket + une base documentaire ; phase 2 = **lecture des commandes et livraisons via connecteurs**
- Ne peut pas modifier, rembourser ou envoyer ; le conseiller relit
- Problèmes : **hallucinations**, confusion entre statuts, **sources non traçables**, **procédures obsolètes**, identité technique **aux droits non revus**, minimisation non automatisée
- **Test d'injection de prompt réussi**, d'où la **suspension de l'extension des connecteurs**
- Risque : glissement progressif vers un **agent** capable d'agir dans le SI

### Attendu
Pas de charte générique : **conditions de poursuite** par cas, données et accès nécessaires, contrôles prioritaires, **place de l'humain**, indicateurs, responsabilités (métier, DSI, DPO, fournisseur), **critères de suspension**. Les deux cas peuvent recevoir des recommandations différentes.
Aspects coût et sobriété : nombre d'appels, contexte transmis, documents indexés, coût par ticket, gain de temps réel.

---

## A12 — Environnement technique

Voir [05_Environnement_technique.md](05_Environnement_technique.md).
Résumé : 4 conteneurs Docker (API FastAPI, PostgreSQL, worker de synchronisation, front nginx), 5 scénarios de panne, une sauvegarde initiale. **Pas de supervision, pas de centralisation de logs, pas de HA, pas de PRA** : c'est à nous de les ajouter.
