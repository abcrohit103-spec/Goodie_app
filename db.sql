CREATE DATABASE goodie_db;
USE goodie_db;

CREATE TABLE employees (
    employee_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    department VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE goodies (
    goodie_id INT AUTO_INCREMENT PRIMARY KEY,
    goodie_name VARCHAR(100),
    quantity_available INT
);

CREATE TABLE distributions (
    distribution_id INT AUTO_INCREMENT PRIMARY KEY,
    employee_id INT,
    goodie_id INT,
    distributed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(employee_id, goodie_id),
    FOREIGN KEY (employee_id) REFERENCES employees(employee_id),
    FOREIGN KEY (goodie_id) REFERENCES goodies(goodie_id)
);
