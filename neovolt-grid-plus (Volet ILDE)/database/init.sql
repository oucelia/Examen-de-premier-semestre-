CREATE TABLE raw_consommation (
    id SERIAL PRIMARY KEY,
    id_pdl VARCHAR(50),
    date TIMESTAMP,
    consommation_kwh FLOAT,
    zone VARCHAR(50)
);

CREATE TABLE raw_meteo (
    id SERIAL PRIMARY KEY,
    date TIMESTAMP,
    zone VARCHAR(50),
    temp_max_c FLOAT,
    temp_min_c FLOAT
);

CREATE TABLE raw_compteurs (
    id SERIAL PRIMARY KEY,
    id_pdl VARCHAR(50),
    zone VARCHAR(50),
    type_compteur VARCHAR(50),
    date_pose TIMESTAMP
);

CREATE TABLE raw_clients (
    id SERIAL PRIMARY KEY,
    id_client VARCHAR(50),
    id_pdl VARCHAR(50),
    type_client VARCHAR(50),
    segment VARCHAR(50),
    commune VARCHAR(100),
    code_postal VARCHAR(10),
    nb_personnes_foyer INT,
    surface_m2 FLOAT,
    type_chauffage VARCHAR(50),
    statut VARCHAR(50),
    date_entree TIMESTAMP
);