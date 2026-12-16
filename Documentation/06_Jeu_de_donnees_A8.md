# 06 — Jeu de données A8 (classeur Excel)

Fichier : `A8 Jeu de données Omniretail Connect.xlsx`

## 1. Structure

| Onglet | Lignes | Champs clés | Sources mélangées |
|--------|--------|-------------|-------------------|
| **CLIENTS** | 300 | `customer_id`, `erp_customer_id`, `email`, `phone`, `first_name`, `last_name`, `customer_type`, `company`, `marketing_consent`, `consent_updated_at`, `source_system`, `updated_at` | CRM (107), ECOM (107), STORE (83), B2B (2), MARKETING (1) |
| **PRODUITS** | 150 | `sku`, `erp_ref`, `pim_ref`, `product_name`, `category`, `price_b2c`, `price_b2b`, `active`, `source_system`, `updated_at` | PIM (76), ERP (73), ECOM (1) |
| **COMMANDES** | 1 000 | `order_id`, `channel`, `customer_id`, `order_date`, `sku`, `quantity`, `unit_price`, `status`, `warehouse`, `payment_status`, `updated_at` | Canaux B2C (365), STORE (320), B2B (315) |
| **STOCKS** | 600 | `snapshot_at`, `location_type`, `location`, `sku`, `physical_stock`, `reserved_stock`, `available_stock`, `source_system` | WMS (452), AVAILABILITY (147), POS (1) |
| **DICTIONNAIRE_DONNEES** | 41 | onglet, champ, description, source | Ce n'est **pas** un référentiel de règles qualité |

Toutes les valeurs sont stockées **en texte** dans Excel (prix, quantités, booléens), d'où un typage à prévoir à l'ingestion.

## 2. Premier profilage (à refaire et à approfondir par le lot 2)

Résultats bruts d'un profilage automatique rapide. **Chaque ligne est une hypothèse à qualifier**, pas une conclusion (A8 §6 : un écart peut venir de la temporalité, du périmètre ou d'une règle métier).

### CLIENTS
| Contrôle | Résultat | Lecture possible |
|----------|----------|------------------|
| `customer_id` unique | 300 / 300 ✅ | Mais l'unicité technique ne garantit pas l'unicité de la personne |
| Même `erp_customer_id` porté par plusieurs `customer_id` | **7 paires** (`C-1010`/`C-1011`, `C-1221`/`C-1900` … `C-1306`/`C-1905`) | **Doublons probables** (même nom, casse différente) et **les 7 paires ont des consentements contradictoires** (YES d'un côté, NO de l'autre) |
| Doublons nom / prénom avec variantes | Ex. `C-1001` « Léa Martin » / `C-1002` « Lea MARTIN » (`l.martin@…`) | Rapprochement flou nécessaire (normalisation des accents et de la casse, email, téléphone) |
| `erp_customer_id` vide | 27 | À croiser avec les commandes : clients **facturés sans ID ERP** (A9 : 0,7 %) |
| **Consentement contradictoire** pour une même personne | `C-1010` NO (CRM) / `C-1011` YES (MARKETING) | Exactement **INC-0726** : quelle valeur fait foi ? (la plus récente ? celle du CRM ?) |
| Consentement vide | 1 | Doit être traité comme **NO** par défaut (RGPD) |
| Formats de téléphone | 6 formats (`0612…`, `06 12 …`, `+33 6 …`, `06.11…`) | Règle de normalisation (E.164) |
| B2B sans `company` | 1 | Règle de complétude |

### PRODUITS
| Contrôle | Résultat | Lecture possible |
|----------|----------|------------------|
| `sku` unique | **145 / 150** : 5 SKU en double | Libellés divergents entre sources : `OC-70017` « Station USB-C DeskDock » (PIM) contre « Dock USB C 9 ports » (ERP) ; 4 autres SKU en double avec une variante « rev. » (révision ERP). Quelle source fait foi ? (A9 : 4,1 % de divergences ERP / PIM) |
| `pim_ref` vide | 9 | Déploiement incomplet du PIM (A3) |
| Produits inactifs | 12 | |
| `price_b2b > price_b2c` | 1 (`OC-55218` : 64,90 B2B contre 59,90 B2C) | Erreur, ou condition B2B volontaire ? **À vérifier avec le métier** |

### COMMANDES
| Contrôle | Résultat | Lecture possible |
|----------|----------|------------------|
| `sku` absent de PRODUITS | **35** | Intégrité référentielle, ou échantillon PRODUITS incomplet ? |
| `customer_id` absent de CLIENTS | **7** | Idem |
| Commande sur produit `active=FALSE` | 64 | Produit désactivé **après** la commande ? Comparer avec `updated_at` |
| `unit_price` ≠ prix catalogue (B2C ou B2B) | 12 | Promo, prix négocié, ou erreur ? |
| Statut `COMPLETED` | 1 | Valeur hors liste (les autres : DELIVERED, SHIPPED, PREPARING, CONFIRMED, CANCELLED) |
| Entrepôt `LILLE-07` | 1 | Une commande magasin, alors que le champ s'appelle `warehouse` (règle métier STORE) |
| Statuts de paiement | PAID 889, REFUNDED 102, FAILED 6, ACCOUNT_OK 3 | Les **6 commandes `FAILED` sont au statut `CONFIRMED`** : paiement échoué mais commande confirmée (les 102 REFUNDED sont toutes CANCELLED, ce qui est cohérent) |

### STOCKS
| Contrôle | Résultat | Lecture possible |
|----------|----------|------------------|
| `available ≠ physical − reserved` (WMS) | 10 | Règle de calcul violée |
| Valeurs négatives | 4 | Anomalie, ou survente réelle ? |
| `sku` absent de PRODUITS | 32 | |
| Instantanés (`snapshot_at`) | 430 lignes à 07:10, le reste étalé jusqu'à 08:00 | **Fraîcheur hétérogène** : ne comparer que des instantanés proches |
| Vue e-commerce vs somme des entrepôts, même instant | Ex. **`OC-88421` : 31 affiché contre 26 réel** ; `OC-91200` : 12 contre 7 | **Le cas INC-0217 / scénario S1** se retrouve dans les données |

## 3. Pistes de règles de gouvernance mesurables (pour P2 / P4)

Choisir **1 à 3 règles**, les appliquer dans la chaîne et mesurer **avant / après** :

| Règle | Domaine | Indicateur | Lien avec le constat |
|-------|---------|-----------|---------------------|
| **R-STK-01** : l'écart entre stock affiché e-commerce et stock disponible WMS doit être ≤ 0 (jamais surestimé), mesuré sur des instantanés de moins de 15 min | Stock | % de SKU en survente potentielle | C1, INC-0217 |
| **R-CLI-01** : une personne = un identifiant maître (rapprochement email normalisé + téléphone E.164 + ERP id) | Client | % de doublons détectés / fusionnés | C6 |
| **R-CLI-02** : en cas de consentements contradictoires, la valeur la plus restrictive (NO) l'emporte, et la valeur vide vaut NO | Client | Nb de clients « opposés » encore « actifs » | C5, INC-0726, RGPD |
| **R-PRD-01** : un SKU n'a qu'une source de vérité par attribut (PIM pour le descriptif, ERP pour le prix) | Produit | Nb de SKU en double / en conflit | C6, A3 |
| **R-CMD-01** : toute commande référence un client et un produit existants | Commande | % d'intégrité référentielle | C6 |
| **R-CMD-02** : pas de commande confirmée, préparée ou expédiée si `payment_status=FAILED` | Commande | Nb de violations (6 au départ) | Contrôle métier |
| **R-SEC-01** : les données exposées à la BI sont pseudonymisées (email et téléphone hachés) | Client | % de colonnes PII exposées | A6 T05 |

## 4. Le pont entre A8 et l'environnement Docker

Les identifiants communs (doc `docs/alignement_A8_V2.md`) permettent de **relier l'analyse de données et la démo technique** :

| Repère | A8 | Docker |
|--------|----|--------|
| Client B2C | `C-1001` (Léa Martin, doublon de `C-1002`) | idem |
| Client B2B | `C-1044` | idem |
| Client SAV | `C-1010` (Paul Bernard, consentement contradictoire avec `C-1011`) | `SAV-002` |
| Produit du scénario stock | `OC-88421` (31 affiché contre 26) | S1 |
| Commandes de référence | `O-260801-001` (B2C), `O-260802-003` (B2B) | idem |

> Idée de démo : **le même produit `OC-88421`** permet de raconter toute l'histoire : l'incident INC-0217 (A7), l'écart dans les données (A8), sa reproduction (S1), sa détection (supervision), sa mesure (chaîne data) et son indicateur (tableau de bord).
