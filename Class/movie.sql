CREATE TABLE movies (
    id integer primary key,
    name VARCHAR(255),
    rating integer,
    year integer 
);
INSERT INTO movies (id, name, rating, year)
VALUES 
  (1, 'Inception', 9, 2010),
  (2, 'The Dark Knight', 10, 2008),
  (3, 'Spirited Away', 9, 2001),
  (4, 'Pulp Fiction', 8, 1994),
  (5, 'Avatar', 7, 2009);


