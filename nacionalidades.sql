create database propiedad_horizontal;

create table usuarios(
usuario_id int auto_increment not null unique primary key,
nombres varchar(25),
apellidos varchar(25),
fecha_nacimiento date,
documento_id int,
numero_documento varchar(20),
nacionalidad_id int,
telefono varchar(20), 
correo varchar(20),
codigo_pais_id int,
rol_id int,
FOREIGN KEY (documento_id) references tipos_documento (documento_id),
FOREIGN KEY (nacionalidad_id) references nacionalidades (nacionalidad_id),
FOREIGN KEY (codigo_pais_id) references codigo_paises (codigo_pais_id),
FOREIGN KEY (rol_id) references roles (rol_id)

);

create table tipos_documento(
documento_id int auto_increment not null unique primary key,
tipo varchar(30)
);

create table nacionalidades(
nacionalidad_id int auto_increment not null unique primary key,
nacionalidad varchar(30)
);

create table codigo_paises(
codigo_pais_id int auto_increment not null unique primary key,
codigo_pais varchar(5)
);

create table roles(
rol_id int auto_increment not null unique primary key,
rol varchar(20)
);

create table propiedades(
propiedad_id int auto_increment not null unique primary key,
bloque varchar(10),
numero varchar(10)
);

create table usuarios_propiedades(
usuario_id int,
propiedad_id int,
PRIMARY KEY (usuario_id, propiedad_id),
FOREIGN KEY (propiedad_id) references propiedades (propiedad_id),
FOREIGN KEY (usuario_id) references usuarios (usuario_id)
);
create table anuncios(
anuncio_id int auto_increment not null unique primary key,
anuncio varchar(255),
descripcion varchar(500),
adjuntos varchar(500),
fecha datetime  default current_timestamp,
registra int,
FOREIGN KEY (registra) references usuarios (usuario_id)
);

create table pqrs(
pqrs_id int auto_increment not null unique primary key,
titulo varchar(255),
descripcion varchar(500),
adjuntos varchar(500),
fecha datetime  default current_timestamp,
registra int,
estado varchar(20), # abierto, en proces, cerrado 
FOREIGN KEY (registra) references usuarios (usuario_id)
);

create table reservas(
reserva_id int auto_increment not null unique primary key,
id_zona int,
propiedad_id int,
fecha_reserva datetime,
fecha_entrega datetime,
estado bool, #aprobado - rechazado
aprueba int,
tarifa_zona_comun_id int,
valor_pagado decimal(12,2),
observaciones varchar(25),
FOREIGN KEY (aprueba) references usuarios (usuario_id),
FOREIGN KEY (id_zona) references zonas_comunes (id_zona),
FOREIGN KEY (propiedad_id) references propiedades (propiedad_id)
);

create table zonas_comunes(
id_zona int auto_increment not null unique primary key,
zona varchar(25),
estado bool
);

create table tarifas_zonas_comunes(
tarifa_zona_comun_id int auto_increment not null unique primary key,
id_zona int,
nombre_tarifa varchar (25),
valor decimal(12,2),
FOREIGN KEY (id_zona) references zonas_comunes (id_zona)
)




