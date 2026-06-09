neovolt-grid-plus (Volet ILDE)/

│

├── api/               # FastAPI (exposition des données)

│   └── main.py

│

├── ingestion/        # CSV → PostgreSQL

│   └── ingest.py

│

├── transformation/   # nettoyage + dataset\_final (ETL)

│   └── pipeline.py

│

├── database/         # SQL + config + tables

│   └── init.sql

│

├── data/             # fichiers CSV (raw data)

│

└── docker-compose.yml





README.md



\# Néovolt - Pipeline Data Engineering





\## Description



Ce projet met en place un pipeline de données complet permettant de :



\- ingérer plusieurs sources de données CSV

\- les stocker dans une base PostgreSQL via Docker

\- les fusionner et transformer via un pipeline ETL en Python

\- créer un dataset final enrichi

\- exposer les données via une API REST avec FastAPI



\---



\## Sources de données



Le projet repose sur 4 tables principales :



\- releves\_consommation (données de consommation)

\- raw\_meteo (données météorologiques)

\- raw\_compteurs (données des compteurs)

\- raw\_clients (données clients)



\---



\## Architecture du pipeline



CSV → Ingestion Python → PostgreSQL → Fusion multi-sources → ETL → Dataset final → API FastAPI



\---



\## Lancement du projet



\### 1. Démarrage des services



```bash

docker compose up --build





\###Création des tables



docker exec -i neovolt\_db psql -U admin -d neovolt < database/init.sql



\###Ingestion des données 



python ingestion/test\_csv.py







\### Vérification des données 



docker exec -it neovolt\_db psql -U admin -d neovolt





\###Transformation des données (ETL)



Le pipeline de transformation permet :



&#x20;1. Fusion de plusieurs sources



Les données suivantes sont combinées :



consommation (releves\_consommation)

météo (raw\_meteo)

compteurs (raw\_compteurs)

clients (raw\_clients)



&#x20;2. Nettoyage des données

suppression des colonnes inutiles (id techniques)

gestion des valeurs manquantes

normalisation des dates et zones

&#x20;3. Feature engineering



Création de variables :



mois

jour de semaine

amplitude de température

&#x20;4. Encodage



Transformation des variables catégorielles avec one-hot encoding :



zone

type\_client

type\_compteur

segment

statut

commune





\###Dataset



data/dataset\_final.csv





\###API



port 8000



Test de l’API

Endpoint principal :

http://127.0.0.1:8000/

Réponse :

{message";"API Néovolt OK"}







\[{"consommation\_kwh":18.14,"temp\_moyenne\_c":null,"temp\_min\_c":null,"temp\_max\_c":null,"puissance\_souscrite\_kva":null,"nb\_personnes\_foyer":null,"surface\_m2":null,"amplitude\_temp":null,"zone\_centre-ville":false,"zone\_coteaux-ouest":true,"zone\_parc-tertiaire":false,"zone\_plateau-est":false,"zone\_rives-sud":false,"zone\_val-nord":false,"zone\_zone-industrielle":false,"mois\_2":false,"mois\_3":false,"mois\_4":false,"mois\_5":false,"mois\_6":false,"mois\_7":false,"mois\_8":false,"mois\_9":false,"mois\_10":false,"mois\_11":false,"mois\_12":false,"jour\_semaine\_1":false,"jour\_semaine\_2":false,"jour\_semaine\_3":false,"jour\_semaine\_4":false,"jour\_semaine\_5":false,"jour\_semaine\_6":false},{"consommation\_kwh":15.01,"temp\_moyenne\_c":null,"temp\_min\_c":null,"temp\_max\_c":null,"puissance\_souscrite\_kva":null,"nb\_personnes\_foyer":null,"surface\_m2":null,"amplitude\_temp":null,"zone\_centre-ville":false,"zone\_coteaux-ouest":true,"zone\_parc-tertiaire":false,"zone\_plateau-est":false,"zone\_rives-sud":false,"zone\_val-nord":false,"zone\_zone-industrielle":false,"mois\_2":false,"mois\_3":false,"mois\_4":false,"mois\_5":false,"mois\_6":false,"mois\_7":false,"mois\_8":false,"mois\_9":false,"mois\_10":false,"mois\_11":false,"mois\_12":false,"jour\_semaine\_1":true,"jour\_semaine\_2":false,"jour\_semaine\_3":false,"jour\_semaine\_4":false,"jour\_semaine\_5":false,"jour\_semaine\_6":false},{"consommation\_kwh":12.31,"temp\_moyenne\_c":null,"temp\_min\_c":null,"temp\_max\_c":null,"puissance\_souscrite\_kva":null,"nb\_personnes\_foyer":null,"surface\_m2":null,"amplitude\_temp":null,"zone\_centre-ville":false,"zone\_coteaux-ouest":true,"zone\_parc-tertiaire":false,"zone\_plateau-est":false,"zone\_rives-sud":false,"zone\_val-nord":false,"zone\_zone-industrielle":false,"mois\_2":false,"mois\_3":false,"mois\_4":false,"mois\_5":false,"mois\_6":false,"mois\_7":false,"mois\_8":false,"mois\_9":false,"mois\_10":false,"mois\_11":false,"mois\_12":false,"jour\_semaine\_1":false,"jour\_semaine\_2":true,"jour\_semaine\_3":false,"jour\_semaine\_4":false,"jour\_semaine\_5":false,"jour\_semaine\_6":false}]









