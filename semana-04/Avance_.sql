-- Construi una tabla usando DDL
CREATE TABLE equipos (
--     COL TIPO REGLAS
    id SERIAL PRIMARY KEY,    
    nombre VARCHAR(100) NOT NULL,
    confederacion VARCHAR(50) NOT NULL,
    grupo CHAR(1),
    ranking_fifa INTEGER NOT NULL,
    clasificado BOOLEAN DEFAULT TRUE,
-- NOW ( ) => La hora actual de la operacion
    fecha_creacion TIMESTAMP DEFAULT NOW()
);


CREATE TABLE jugadores (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    posicion VARCHAR(50) NOT NULL,
    dorsal INTEGER NOT NULL,
    activo BOOLEAN DEFAULT TRUE,
    fecha_nacimiento DATE,
    equipo_id INTEGER NOT NULL REFERENCES equipos(id)
);

-- RETO 02
-- Construir la tabla posiciones_por_grupo
-- Construir la tabla partidos
-- OPCIONAL : Construir la tabla goles

CREATE TABLE posiciones_por_grupo(
    id SERIAL PRIMARY KEY,
    grupo CHAR(1) NOT NULL,
    pj INTEGER NOT NULL,
    pg INTEGER NOT NULL,
    pe INTEGER NOT NULL,
    gf INTEGER NOT NULL,
    gc INTEGER NOT NULL,
    puntos INTEGER NOT NULL,
    equipo_id INTEGER NOT NULL REFERENCES equipos(id)
);

CREATE TABLE partidos(
    id SERIAL PRIMARY KEY,
    goles_local INTEGER DEFAULT 0,
    goles_visitante INTEGER DEFAULT 0,
    fase VARCHAR(50),
    fecha TIMESTAMP NOT NULL,
    local_id INTEGER NOT NULL REFERENCES equipos(id),
    visitante_id INTEGER NOT NULL REFERENCES equipos(id)
);

CREATE TABLE goles(
    id SERIAL PRIMARY KEY,
    minuto INTEGER NOT NULL,
    es_penal BOOLEAN DEFAULT TRUE,
    partido_id INTEGER NOT NULL REFERENCES partidos(id),
    jugador_id INTEGER NOT NULL REFERENCES jugadores(id)
);

-- Modificaciones de una tabla
CREATE TABLE prueba(
    id SERIAL PRIMARY KEY,
    goles_local INTEGER DEFAULT 0,
    goles_visitante INTEGER DEFAULT 0,
    fase VARCHAR(50),
    fecha DATE
);

-- Agrega la columna tv_emisora a la tabla prueba
ALTER TABLE prueba
ADD COLUMN tv_emisora VARCHAR(50);

-- Eliminar la columna fase
ALTER TABLE prueba
DROP COLUMN fase;

-- Modificar el tipo de dato de la columna fecha
ALTER TABLE prueba
ALTER COLUMN fecha TYPE TIMESTAMP;

-- Modificar el nombre de la tabla de prueba a partidos2
ALTER TABLE prueba
RENAME TO partidos2;

-- Agregar una llave foranea 
ALTER TABLE partidos2
ADD CONSTRAINT fk_equipos
FOREIGN KEY (local_id)
REFERENCES equipos(id);
;

-- GRUPO A
INSERT INTO equipos (nombre, confederacion, grupo, ranking_fifa) VALUES
    ('Argentina', 'CONMEBOL', 'A', 1),
    ('Perú', 'CONMEBOL', 'A', 31),
    ('Chile', 'CONMEBOL', 'A', 42),
    ('Canadá', 'CONCACAF', 'A', 48);


-- GRUPO B
INSERT INTO equipos (nombre, confederacion, grupo, ranking_fifa) VALUES
    ('España', 'UEFA', 'B', 8),
    ('Países Bajos', 'UEFA', 'B', 6),
    ('Japón', 'AFC', 'B', 17),
    ('Marruecos', 'CAF', 'B', 13);

-- GRUPO C
INSERT INTO equipos (nombre, confederacion, grupo, ranking_fifa) VALUES
    ('Brasil', 'CONMEBOL', 'C', 5),
    ('Uruguay', 'CONMEBOL', 'C', 14),
    ('Croacia', 'UEFA', 'C', 9),
    ('Camerún', 'CAF', 'C', 38);

-- GRUPO D
INSERT INTO equipos (nombre, confederacion, grupo, ranking_fifa) VALUES
    ('Francia', 'UEFA', 'D', 2),
    ('Inglaterra', 'UEFA', 'D', 4),
    ('EE.UU.', 'CONCACAF', 'D', 11),
    ('Australia', 'AFC', 'D', 39);
	
-- INSERT INTO <Tabla> ( COLUMNAS ) VALUES ( <valores> )
INSERT INTO equipos (nombre, confederacion, grupo, ranking_fifa) VALUES
    ('Bolivia', 'CONMEBOL', 'E', 44);

-- CONSULTAR LA INFORMACION (VER)
-- Consultar columnas en especifco
SELECT nombre, confederacion FROM equipos;
SELECT nombre, grupo, confederacion FROM equipos;

-- Consultar todas las columnas de una tabla
SELECT * FROM equipos;

-- Con filtros (WHERE) => Donde
SELECT * FROM equipos WHERE grupo = 'A';
SELECT * FROM equipos WHERE ranking_fifa < 11;
SELECT * FROM equipos WHERE confederacion = 'CONMEBOL';
-- Para expresar diferente != ó <>
SELECT * FROM equipos WHERE confederacion <> 'CONMEBOL';

-- Operadores logicos
-- AND => Deben de cumplirse las 2 condiciones
SELECT * 
FROM equipos 
WHERE confederacion <> 'CONMEBOL' AND ranking_fifa < 11;

-- OR 
SELECT *
FROM equipos
WHERE grupo = 'A' OR  grupo = 'C';

-- ORDENAMIENTO ASC o DESC
SELECT * FROM equipos
ORDER BY ranking_fifa ASC;

SELECT * FROM equipos
ORDER BY ranking_fifa DESC;

SELECT * FROM equipos
ORDER BY nombre ASC;

-- Ordenar mis registros por la fecha de creacion
-- en primer lugar aparezca el ulitmo registro
SELECT * FROM equipos
ORDER BY fecha_creacion DESC;

-- SELECT
-- FROM
-- WHERE
-- GROUP BY
-- HAVING
-- ORDER BY
-- LIMIT

-- Se necesita todos los los equipos que juegan en la uefa
-- y que ranking sea menor a 15 y ademas estos deben
-- de estar ordenados por su ranking de menor a mayor
-- como maximo muestrame a los 3 primeros
SELECT *
FROM equipos
WHERE confederacion = 'UEFA' AND ranking_fifa < 15
ORDER BY ranking_fifa ASC
LIMIT 4;

-- Grupo A
INSERT INTO jugadores (nombre, posicion, dorsal, equipo_id) VALUES
    ('Lionel Messi', 'Delantero', 10, 1),
    ('Julián Álvarez', 'Delantero', 9, 1),
    ('Enzo Fernández', 'Mediocampista', 8, 1),
    ('Paolo Guerrero', 'Delantero', 9, 2),
    ('André Carrillo', 'Extremo', 18, 2),
    ('Renato Tapia', 'Mediocampista', 13, 2),
    ('Alexis Sánchez', 'Delantero', 7, 3),
    ('Arturo Vidal', 'Mediocampista', 8, 3),
    ('Gary Medel', 'Defensa', 17, 3),
    ('Alphonso Davies', 'Lateral', 19, 4),
    ('Jonathan David', 'Delantero', 9, 4),
    ('Tajon Buchanan', 'Extremo', 11, 4);

-- Grupo B
INSERT INTO jugadores (nombre, posicion, dorsal, equipo_id) VALUES
    ('Lamine Yamal', 'Extremo', 19, 5),
    ('Pedri', 'Mediocampista', 8, 5),
    ('Rodri', 'Mediocampista', 16, 5),
    ('Memphis Depay', 'Delantero', 9, 6),
    ('Frenkie de Jong', 'Mediocampista', 21, 6),
    ('Virgil van Dijk', 'Defensa', 4, 6),
    ('Takefusa Kubo', 'Extremo', 14, 7),
    ('Wataru Endo', 'Mediocampista', 6, 7),
    ('Daichi Kamada', 'Mediocampista', 8, 7),
    ('Achraf Hakimi', 'Lateral', 2, 8),
    ('Youssef En-Nesyri', 'Delantero', 19, 8),
    ('Sofyan Amrabat', 'Mediocampista', 4, 8);

-- Grupo C
INSERT INTO jugadores (nombre, posicion, dorsal, equipo_id) VALUES
    ('Vinícius Jr.', 'Extremo', 7, 9),
    ('Neymar', 'Delantero', 10, 9),
    ('Marquinhos', 'Defensa', 5, 9),
    ('Federico Valverde', 'Mediocampista', 15, 10),
    ('Darwin Núñez', 'Delantero', 9, 10),
    ('Ronald Araújo', 'Defensa', 4, 10),
    ('Luka Modrić', 'Mediocampista', 10, 11),
    ('Mateo Kovačić', 'Mediocampista', 11, 11),
    ('Josip Gvardiol', 'Defensa', 24, 11),
    ('André-Frank Zambo Anguissa', 'Mediocampista', 8, 12),
    ('Vincent Aboubakar', 'Delantero', 10, 12),
    ('Karl Toko Ekambi', 'Delantero', 12, 12);

-- Grupo D
INSERT INTO jugadores (nombre, posicion, dorsal, equipo_id) VALUES
    ('Kylian Mbappé', 'Delantero', 10, 13),
    ('Antoine Griezmann', 'Delantero', 7, 13),
    ('Aurélien Tchouaméni', 'Mediocampista', 14, 13),
    ('Harry Kane', 'Delantero', 9, 14),
    ('Jude Bellingham', 'Mediocampista', 10, 14),
    ('Declan Rice', 'Mediocampista', 4, 14),
    ('Christian Pulisic', 'Extremo', 10, 15),
    ('Weston McKennie', 'Mediocampista', 8, 15),
    ('Tyler Adams', 'Mediocampista', 4, 15),
    ('Mathew Ryan', 'Portero', 1, 16),
    ('Ajdin Hrustic', 'Mediocampista', 23, 16),
    ('Harry Souttar', 'Defensa', 4, 16);

-- RETO:01 
-- Mostrar todos los jugadores que juegan de Delantero y tienen el dorsal 9
SELECT *
FROM jugadores
WHERE posicion ILIKE 'delantero'
AND dorsal = 9;
-- RETO:02
-- Mostrar todos los jugadores que juegan de Portero y ademas los nombres deben estar de forma ASC
SELECT *
FROM jugadores
WHERE posicion ILIKE 'portero'
ORDER BY nombre ASC;
-- RETO:03
-- Mostrar todos los jugadores que juegan en el equipo de Brazil, ademas deben de ser delanteros
-- y estos deben de estar ordenados dorsal DESC
SELECT *
FROM equipos
WHERE nombre ILIKE 'Brasil';

SELECT *
FROM jugadores
WHERE equipo_id = 9 AND posicion ILIKE 'delantero'
ORDER BY dorsal DESC;

INSERT INTO jugadores (nombre, posicion, dorsal, equipo_id) VALUES
    ('Arnold Gallegos', 'PorTerO', 1, 13);

SELECT *
FROM jugadores
WHERE posicion ILIKE 'Portero';

-- Devolver a los jugadores que su nombre inicia con Ar......
SELECT *
FROM jugadores
WHERE nombre ILIKE 'ar%';

-- Devolver a los jugadores que en su nombre contengan uro
SELECT *
FROM jugadores
WHERE nombre ILIKE '%ey%';

-- Devolver a los jugadores que en su nombre al final contengan s
SELECT *
FROM jugadores
WHERE nombre ILIKE '%s';
