CREATE TABLE IF NOT EXISTS disease(
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) UNIQUE NOT NULL,
    description TEXT,
    treatment TEXT
);

CREATE TABLE IF NOT EXISTS symptom(
    id SERIAL PRIMARY KEY,
    symptom_name VARCHAR(100) UNIQUE NOT NULL
);

CREATE TABLE IF NOT EXISTS rule(
    id SERIAL PRIMARY KEY,
    disease_id INTEGER REFERENCES disease(id)
);

CREATE TABLE IF NOT EXISTS rule_symptom(
    rule_id INTEGER REFERENCES rule(id),
    symptom_id INTEGER REFERENCES symptom(id),
    PRIMARY KEY(rule_id, symptom_id)
);

CREATE TABLE IF NOT EXISTS consultation(
    id SERIAL PRIMARY KEY,
    diagnosis VARCHAR(100),
    confidence NUMERIC(5,2),
    consultation_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);