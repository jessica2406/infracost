CREATE TABLE IF NOT EXISTS metrics (
    id SERIAL PRIMARY KEY,
    service_name VARCHAR(50) NOT NULL,
    cpu_percent FLOAT NOT NULL,
    memory_percent FLOAT NOT NULL,
    requests_per_min INTEGER NOT NULL,
    latency_ms FLOAT NOT NULL,
    error_rate FLOAT NOT NULL,
    timestamp TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS costs (
    id SERIAL PRIMARY KEY,
    service_name VARCHAR(50) NOT NULL,
    cpu_cost FLOAT NOT NULL,
    memory_cost FLOAT NOT NULL,
    request_cost FLOAT NOT NULL,
    total_cost FLOAT NOT NULL,
    timestamp TIMESTAMPTZ DEFAULT NOW()
);