create table prodotto(
id_prodotto serial primary key,
nome Varchar(100) not null,
prezzo Numeric(10,2) not null,
categoria Varchar(100));

create table dipartimento(
id_dipartimento serial primary key,
reparto Varchar(50) not null unique,
sede Varchar(100))
budget numeric(12,2);;

create table dipendente(
id serial primary key,
nome Varchar(100) not null,
cognome varchar(100)  not null,
email varchar(50) not null unique,
data_di_assunzione DATE,
stipendio numeric(10,2),
id_dipartimento int,
FOREIGN key (id_dipartimento)
references dipartimento(id_dipartimento)
on delete cascade);
