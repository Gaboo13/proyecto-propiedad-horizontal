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






/* 
create table bitacora_visitas(
visita_id int auto_increment not null unique primary key,
nombre_visitante varchar(25),
apellido_visitante varchar(25),
documento_id int,
numero_documento varchar(20),
nacionalidad_id int,
placa_vehiculo varchar(10),
fecha_entrada datetime default current_timestamp,
fecha_salida datetime,
propiedad_id int,
parqueadero_id int,
tipo_cobro_id int,
registra int,
FOREIGN KEY (registra) references usuarios (usuario_id),
FOREIGN KEY (tipo_cobro_id) references tipos_cobros_parqueadero (tipo_cobro_id),
FOREIGN KEY (documento_id) references tipos_documento (documento_id),
FOREIGN KEY (nacionalidad_id) references nacionalidades (nacionalidad_id),
FOREIGN KEY (propiedad_id) references propiedades (propiedad_id),
FOREIGN KEY (parqueadero_id) references parqueaderos (parqueadero_id)
);


create table bitacora_paquetes(
paquete_id int auto_increment not null unique primary key,
entrega varchar(50),
propiedad_id int,
fecha_entrada datetime default current_timestamp,
fecha_salida datetime,
registra int,
recibe int,
firma_entrega varchar(255),
observaciones varchar(255),
FOREIGN KEY (registra) references usuarios (usuario_id),
FOREIGN KEY (recibe) references usuarios (usuario_id),
FOREIGN KEY (propiedad_id) references propiedades (propiedad_id)
);
 */



/* create table parqueaderos(
parqueadero_id int auto_increment not null unique primary key,
parqueadero varchar(5),
zona varchar(20),
estado bool,
parqueadero_tipo_id int,
Foreign key (parqueadero_tipo_id) references tipos_parqueadero (parqueadero_tipo_id)
);

create table tipos_parqueadero(
parqueadero_tipo_id int auto_increment not null unique primary key,
tipo varchar(25)
); */

/* create table bitacora_parqueadero(
bitacora_parqueadero_id int auto_increment not null unique primary key,
parqueadero_id int,
vehiculo_id int,
fecha_ingreso datetime default current_timestamp,
fecha_salida datetime null,
registro int,
FOREIGN KEY (registro) references usuarios (usuario_id),
FOREIGN KEY (parqueadero_id) REFERENCES parqueaderos (parqueadero_id),
FOREIGN KEY (vehiculo_id) REFERENCES vehiculos (vehiculo_id)

); */

/* create table asignaciones_parqueadero(
asignacion_id int auto_increment not null unique primary key,
parqueadero_id int,
vehiculo_id int,
registro int,
FOREIGN KEY (registro) references usuarios (usuario_id),
FOREIGN KEY (parqueadero_id) REFERENCES parqueaderos (parqueadero_id),
FOREIGN KEY (vehiculo_id) REFERENCES vehiculos (vehiculo_id)
);


create table costos_parqueadero(
costo_parqueadero_id int auto_increment not null unique primary key,
tipo_cobro_id int,
costo decimal(12,2),
FOREIGN KEY (tipo_cobro_id) references 1tipos_cobros_parqueadero (tipo_cobro_id)
);


create table tipos_cobros_parqueadero(
tipo_cobro_id int auto_increment not null unique primary key,
periocidad varchar(25), #Mensual, anual, semestral, diario, hora
tipo varchar(25) #propietarios, visitantes
);


create table vehiculos(
vehiculo_id int auto_increment not null unique primary key,
placa varchar(25),
marca varchar(30),
modelo varchar(30),
vehiculo_tipo_id int,
usuario_id int,
FOREIGN KEY (vehiculo_tipo_id) references tipos_vehiculo (vehiculo_tipo_id),
FOREIGN KEY (usuario_id) references usuarios (usuario_id)
);

create table tipos_vehiculo(
vehiculo_tipo_id int auto_increment not null unique primary key,
tipo varchar(25)
);


create table cobros_administracion(
cobro_administracion_id int auto_increment not null unique primary key,
valor decimal(12,2)
);

create table estados_cuenta(
estado_cuenta_id int auto_increment not null unique primary key,
estado varchar(20), #Pendiente, Al dia, Vencido
propiedad_id int,
fecha_Vencimiento date,
total_administracion_vencida decimal(12,2),
total_parqueadero_vencido  decimal(12,2),
porcentaje_intereses decimal(10,2),
mes int,
anio int,
FOREIGN KEY (propiedad_id) references propiedades (propiedad_id)

);

create table recibos_caja(
recibos_caja_id int auto_increment not null unique primary key,
estado_cuenta_id int,
fecha_pago datetime default current_timestamp,
tipo_pago varchar(25), #administracion - parqueadero - zona comun
metodo_pago varchar(25), #transferencia - efectivo
soporte_pago varchar(255),
registra int,
FOREIGN KEY (registra) references usuarios (usuario_id),
FOREIGN KEY (estado_cuenta_id) references estados_cuenta (estado_cuenta_id)
);
 */