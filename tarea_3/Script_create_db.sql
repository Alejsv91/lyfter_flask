-- SCHEMA: lyfter_tarea_tres
-- DROP SCHEMA IF EXISTS lyfter_tarea_tres;

CREATE SCHEMA IF NOT EXISTS lyfter_tarea_tres
    AUTHORIZATION alejandrosolanovega;

SET search_path TO lyfter_tarea_tres;

-- 1. Tabla de Usuarios
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL
);

INSERT INTO users (full_name)
VALUES 
    ('María Rodríguez'), 
    ('Ana Benavides'), 
    ('José Cordero'), 
    ('Enrique Castro');

-- 2. Tabla de Direcciones (Todas obligatoriamente con usuario)
CREATE TABLE IF NOT EXISTS addresses (
    id SERIAL PRIMARY KEY,
    description VARCHAR(200) NOT NULL,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE
);

INSERT INTO addresses (description, user_id)
VALUES 
    ('San Juan, calle 1', 1), 
    ('San José, San Pedro', 2), 
    ('Alajuela, San Ramón', 3), 
    ('Puntarenas, Jacó', 4);

-- 3. Tabla de Automóviles (Pueden no tener usuario asociado)
CREATE TABLE IF NOT EXISTS cars (
    id SERIAL PRIMARY KEY,
    license_plate VARCHAR(20) NOT NULL UNIQUE,
    user_id INTEGER NULL REFERENCES users(id) ON DELETE SET NULL
);

INSERT INTO cars (license_plate, user_id)
VALUES 
    ('ABC-123', 1), 
    ('USB-444', 2), 
    ('RTV-546', 3), 
    ('UPS-897', 4), 
    ('PLS-498', NULL)
ON CONFLICT (license_plate) DO NOTHING;
