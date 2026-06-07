\# Structure du Pipilines



neovolt-grid-plus/



├── api/

│   ├── main.py

│   └── Dockerfile

│

├── ingestion/

│   └── test\_csv.py

│

├── database/

│   └── init.sql

│

├── data/

│   └── releves\_consommation.csv

│

├── docker-compose.yml

│

├── README.md







README.md



\# Néovolt - Pipeline Data Engineering



\## Description



Ce projet met en œuvre un pipeline de données permettant d'ingérer des relevés de consommation électrique depuis un fichier CSV vers une base PostgreSQL puis d'exposer ces données via une API REST développée avec FastAPI.



\## Technologies utilisées



\* Python

\* Pandas

\* PostgreSQL

\* FastAPI

\* Docker

\* Docker Compose



\## Architecture



CSV → Pipeline Python → PostgreSQL → API FastAPI



\## Lancement du projet



\### Démarrage des services



docker compose up --build



\### Vérification des conteneurs



docker ps



Conteneurs attendus :



\* neovolt\_db

\* neovolt\_api



\## Création de la table



docker exec -i neovolt\_db psql -U admin -d neovolt < database/init.sql



\## Ingestion des données



py ingestion/test\_csv.py



\## Vérification des données



docker exec -it neovolt\_db psql -U admin -d neovolt



Puis :



SELECT COUNT(\*) FROM releves\_consommation;



Résultat attendu :



506130 lignes



\## Test de l'API



Endpoint principal :



http://127.0.0.1:8000/



Réponse :



{"message":"API Néovolt OK"}



Endpoint consommation :



http://127.0.0.1:8000/consommation?limit=5



Retour :



Données au format JSON.

{"id\_pdl":"PDL-000001","consommation\_kwh":18.14,"zone":"Coteaux-Ouest"},{"id\_pdl":"PDL-000001","consommation\_kwh":15.01,"zone":"Coteaux-Ouest"},{"id\_pdl":"PDL-000001","consommation\_kwh":12.31,"zone":"Coteaux-Ouest"},{"id\_pdl":"PDL-000001","consommation\_kwh":18.79,"zone":"Coteaux-Ouest"},{"id\_pdl":"PDL-000001","consommation\_kwh":15.25,"zone":"Coteaux-Ouest"}





