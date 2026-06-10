drop table if exists participaciones;
drop table if exists torneos;
drop table if exists jugadores;
drop table if exists juegos;

create table juegos (
juego_id serial primary key,
titulo varchar(80) not null,
categoria varchar(40) not null
);

create table jugadores (
jugador_id serial primary key,
nickname varchar(40) not null,
pais varchar(40) not null,
edad int not null
);

create table torneos (
torneo_id int primary key,
nombre varchar(80) not null,
juego_id int references juegos(juego_id),
premio_usd numeric(10,2) not null,
fecha date not null
);

create table participaciones (
torneo_id int not null references torneos(torneo_id),
jugador_id int not null references jugadores(jugador_id),
posicion int not null,
puntos int not null,
primary key(torneo_id, jugador_id)
)