# Retail Data Pipeline & Business Intelligence

## Présentation du projet

Ce projet consiste à concevoir et développer un pipeline de données complet à partir du jeu de données public Olist (e-commerce brésilien).

L'objectif est de transformer des fichiers CSV bruts en données structurées et exploitables pour l'analyse décisionnelle, puis de construire un tableau de bord interactif avec Power BI.

## Architecture du projet

**CSV → Python → MySQL RAW → STAGING → Data Warehouse → Power BI**

### 1. Extraction et ingestion — Python

- Extraction des 9 fichiers CSV du dataset Olist.
- Chargement des données dans MySQL.
- Gestion des chargements par lots.
- Gestion des connexions et des erreurs.

### 2. Stockage et transformation — MySQL

Mise en place de trois couches :

- **RAW :** conservation des données sources.
- **STAGING :** préparation et structuration des données.
- **Data Warehouse :** organisation des données pour l'analyse.

### 3. Modélisation décisionnelle

Création de dimensions :
- `dim_customers`
- `dim_products`
- `dim_sellers`
- `dim_date`
- `dim_location`

Création de la table de faits :
- `fact_orders_items`

La table de faits contient 112 650 lignes, avec une granularité d'une ligne par article commandé.

### 4. Tests et qualité

- Tests automatisés avec Pytest.
- Vérification des fonctions d'extraction et de chargement.
- Contrôles de qualité des données.

### 5. Business Intelligence — Power BI

Création de vues SQL analytiques et d'un rapport Power BI comprenant :

- Vue globale des performances commerciales.
- Analyse des vendeurs.
- Analyse géographique.
- Évolution mensuelle du chiffre d'affaires.
- Répartition des commandes par statut.
- Filtres interactifs.

## Résultats clés

| Indicateur | Résultat |
|---|---:|
| Commandes | 98 666 |
| Articles vendus | 112 650 |
| Chiffre d'affaires produits | 13 591 643,70 R$ |
| Frais de livraison | 2 251 909,54 R$ |
| Chiffre d'affaires total, livraison incluse | 15 843 553,24 R$ |
| Vendeurs | 3 095 |

## Technologies utilisées

- Python 3.14
- Pandas
- MySQL 8.0
- SQL
- Pytest
- uv
- Power BI Desktop
- Git

## Objectifs pédagogiques et compétences développées

Ce projet permet de mettre en pratique :

- L'ingestion de données avec Python.
- La manipulation de données avec Pandas.
- La conception d'une base de données MySQL.
- La transformation des données avec SQL.
- La modélisation dimensionnelle.
- Les tests automatisés.
- La création de rapports décisionnels avec Power BI.

## Conclusion

Ce projet illustre la réalisation d'une chaîne complète de traitement et de valorisation des données, depuis les fichiers sources jusqu'à la restitution des indicateurs métier dans un tableau de bord interactif.

###VUE-GLOBALE

![Agent Superviseur](ANALYSE-image/vue%20globale.PNG)

###ANALYSE-GEOGRAPHIQUE

![Agent Superviseur](ANALYSE-image/analyse%20geographique.PNG)

###ANALYSE-VENDEURS

![Agent Superviseur](ANALYSE-image/analyse%20des%20vendeurs.PNG)
