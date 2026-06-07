CREATE TABLE releves_consommation (
    id SERIAL PRIMARY KEY,
    id_pdl VARCHAR(50),
    consommation_kwh FLOAT,
    zone VARCHAR(50)
);