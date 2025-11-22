CREATE DATABASE biblioteca;

USE biblioteca;

CREATE TABLE libros (
    codigo VARCHAR(6) PRIMARY KEY,
    titulo VARCHAR(100),
    autor VARCHAR(100),
    anio INT,
    categoria VARCHAR(50)
);

SELECT * FROM libros;


