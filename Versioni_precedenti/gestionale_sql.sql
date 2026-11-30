#ESERCITAZIONE 19.11 
'''
1) Creazione della Tabella dipartimento: Deve contenere un identificativo
univoco, il nome del reparto (obbligatorio e non duplicabile), la sede
2) Tabella dipendente: Deve contenere un identificativo univoco, nome,
cognome, email (univoca e obbligatoria), data di assunzione, stipendio e
una chiave esterna (FOREIGN KEY) collegata alla tabella dipartimento. La
relazione deve essere configurata obbligatoriamente con la regola ON
DELETE CASCADE.
'''
create table dipartimento(
id_dipartimento serial primary key,
reparto Varchar(50) not null unique,
sede Varchar(100));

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

create table cliente(
id_cliente serial primary key,
nome varchar (50) not null,
cognome Varchar(50) not null,
nascita Date not null,
email varchar(100) unique not null);

#aggiungo elementi in tabella clienti
insert into cliente(nome, cognome, nascita, email) values
('Marco','Carta','1980-03-23','client1@gmail.com'),
('Noemi','Nasti','1995-01-23','client2@gmail.com'),
('Marco','Mengoni','1996-07-11','client3@gmail.com'),
('Antonello','Venditti','1999-10-10','client4@gmail.com'),
('Fiorella','Mannoia','2000-05-30','client5@gmail.com');


'''3) Aggiungere modificando lo schema della tabella dipartimento il campo
budget.'''
alter table dipartimento
add column budget numeric(12,2);
'''4) Inserisci almeno 5 dipartimenti dislocati in sedi differenti assegnando a
ciascuno un budget.'''
insert into dipartimento( reparto, sede,budget) values
('Informatica','Roma',16000),
('Marketing','Napoli',12000),
('Legale','Torino',31000),
('Vendita','Firenze',23000),
('Risorse Umane','Milano',9000);

"""5) Inserisci almeno 8 dipendenti distribuendone 
l'appartenenza sui vari dipartimenti.
PS: Assicurati di inserire almeno tre dipendenti che condividano lo stesso cognome ma abbiano nome diverso."""
insert into dipendente( nome, cognome,email,data_di_assunzione,stipendio, id_dipartimento) values
('Anna','Russo','qwerty@gmail.com','2020-11-10', 1600,1),
('Francesco','Di Lorenzo','qwerty2@gmail.com','2000-02-18', 2200,2),
('Giuseppe','Merola','qwerty3@gmail.com','2022-04-01', 1750,3),
('Gianni','Celeste','qwerty4@gmail.com','2025-12-12', 1500,4),
('Lucia','Marino','qwerty5@gmail.com','2026-07-16', 1900,5),
('Romeo','Forte','qwerty6@gmail.com','1997-01-02', 1800,2),
('Giulietta','Marino','qwerty7@gmail.com','2021-06-10', 1600,2),
('Giovanni','Marano','qwerty8@gmail.com','2007-09-12', 2100,1),
('Pasqualina','Marino','qwerty9@gmail.com','2023-09-11', 2000,3);


"""6) Esegui l'eliminazione di un dipartimento che ha dei dipendenti collegati e
verifica tramite query (quindi effettua una select anche sulla seconda
tabella) che la cancellazione si propaghi correttamente anche ai dipendenti
associati."""
select *
from dipendente
where id_dipartimento = 1;

delete from dipartimento
where id_dipartimento = 1;

select from dipendente
where id_dipartimento = 1;

'''7) Scrivi una query per estrarre tutti i dipendenti applicando un ordinamento
prima per cognome e poi per nome'''
select*
from dipendente order by cognome asc, nome asc;

'''8) Trova il dipendente assunto più di recente in azienda.'''
select *
from dipendente 
order by data_di_assunzione desc
limit 1;

'''9) Scrivi il comando per svuotare completamente la tabella dipendente
potendo nuovamente ripartire da 0 con successivo inserimento degli ID
tramite autoincremento (RESTART)'''
truncate table dipendente restart identity;

'''10) Popola nuovamente la tabella notando gli effetti con almeno altri 10
dipendenti'''
insert into dipendente( nome, cognome,email,data_di_assunzione,stipendio, id_dipartimento) values
('Maria','Russo','qwerty10@gmail.com','2020-11-10', 1600,2),
('Francesco','Esterni','qwerty11@gmail.com','2000-02-18', 2200,2),
('Mario','Merola','qwerty12@gmail.com','2022-04-01', 1750,3),
('Mariano','Grande','qwerty13@gmail.com','2025-12-12', 1500,4),
('Mario','Marte','qwerty14@gmail.com','2026-07-16', 1900,5),
('Romeo','Debole','qwerty15@gmail.com','1997-01-02', 1800,2),
('Pasquale','Marino','qwerty16@gmail.com','2021-06-10', 1600,2),
('Fiorenza','Marano','qwerty17@gmail.com','2007-09-12', 2100,5),
('Francesca','Marino','qwerty18@gmail.com','2024-09-11', 2000,3),
('Francesca','Spierto','qwerty19@gmail.com','2024-09-11', 2000,3);

'''11) Estrarre tutti i dipendenti che appartengono al dipartimento 1 oppure al
dipartimento 3'''
select*
from dipendente
where id_dipartimento = 1 or id_dipartimento = 3;
'''12) Estrarre tutti i dipendenti che non hanno una data di assunzione
valorizzata. Se non è presente un record in tabella che soddisfa la query,
aggiungerlo e poi estrarlo.'''

insert into dipendente( nome, cognome,email,data_di_assunzione,stipendio, id_dipartimento) values
('Marianna','Negoziato','qwerty20@gmail.com',Null, 1600,2);

#estrazione
select*
from dipendente
where data_di_assunzione is null;

'''13) Scrivi una query per estrarre i primi 5 dipendenti ordinati per stipendio
decrescente'''
select*
from dipendente
order by stipendio desc
limit 5;

'''14) Aggiornare lo stipendio di tutti i dipendenti aumentandolo del 5% per quelli
che lavorano nel dipartimento 3 e hanno come seconda lettera del
cognome una “a”'''
update dipendente
set stipendio = stipendio*1.05
where id_dipartimento = 3 and cognome like '_a%';

'''15) Prova a eseguire un UPDATE senza la clausola WHERE e osserva cosa
succede. Descrivere il modo corretto di farlo'''
update dipendente 
set stipendio = 2500;
#viene inserito a tutti i dipendenti 2500 di stipendio il modo corretto sarebbe indicare anche il dipendente specifico

update dipendente 
set stipendio = 2500
where id_dipendente = 12
#oppure con begin - rollback
begin;
update dipendente 
set stipendio = 2500;
select * from dipendente;
rollback;

'''16) Successivamente si vuole inserire in questo contesto anche una tabella
PRODOTTO con nome, prezzo, categoria come attributi.
Cercare il modo corretto per poterla unire alle precedenti tabelle già
esistenti (magari creando una nuova tabella VENDITA oppure a discrezione
vostra) e far notare come dovranno essere fatte le varie relazioni.
Scrivere quindi le query per poterle creare ed individuare correttamente le
chiavi'''

create table prodotto(
id_prodotto serial primary key,
nome Varchar(100) not null,
prezzo Numeric(10,2) not null,
categoria Varchar(100));

create table vendita(
id_vendita serial primary key,
id_prodotto int references prodotto(id_prodotto) on delete restrict,
id_dipendente int references dipendente(id) on delete restrict,
id_cliente int  references cliente(id_cliente) on delete set null,
data_vendita DATE not null);

#17) Inserite almeno 10 prodotti differenti
insert into prodotto(nome, prezzo,categoria) values
('computer',1250,'Elettronica'),
('scrivania',90,'Arredo'),
('cuffie',100,'Elettronica'),
('TV',600,'Elettronica'),
('smart watch',150,'Elettronica'),
('hard disk',120,'Elettronica'),
('powerbank',20,'Elettronica'),
('videogioco',25,'Elettronica'),
('sedia',100,'Arredo'),
('stampante',155,'Elettronica');

#inseriamo anche vendita
insert into vendita(id_dipendente, id_prodotto,id_cliente, data_vendita) values
(1,1,1,'2026-09-11'),
(2,2,2,'2023-09-02'),
(3,3,3,'2024-02-01'),
(4,4,4,'2026-10-10'),
(5,5,5,'2026-09-11'),
(6,6,5,'2023-09-02'),
(7,7,1,'2025-10-10'),
(8,8,2,'2025-09-11'),
(9,9,3,'2023-09-02'),
(10,10,4,'2023-09-02');


#18) Estrarre i 3 prodotti con il prezzo più alto presenti a catalogo.
select*
from prodotto
order by prezzo desc
limit 3;

#19) Visualizzate tutti i prodotti filtrando per una specifica categoria (es.
Elettronica).
select*
from prodotto
where categoria = 'Elettronica';

#20) Visualizzate tutti i prodotti filtrando per 2 categorie
select*
from prodotto
where categoria in ('Elettronica','Arredo');

#21) Elencate tutti i prodotti ordinandoli per prezzo in modo decrescente, e in
caso di parità, in ordine alfabetico per nome.
select*
from prodotto
order by prezzo desc, nome asc;

#22) un aumentare il prezzo del 10% di un prodotto specifico identificandolo
tramite la sua chiave primaria

update prodotto
set prezzo = stipendio*1.10
where id_prodotto = 3;

#verifica
SELECT *
FROM prodotto
WHERE id_prodotto = 3;

#23) Eliminate un prodotto dal catalogo (verificare esplicando la risposta, che
cosa succede nel caso ci siano tabelle collegate a prodotto)
DELETE FROM prodotto
WHERE id_prodotto = 1;
#Leliminazione viene bloccata dal database perché il prodotto è associato 
a una vendita e ho utilizzato ON DELETE RESTRICT. Quindi prima cancello le vendite collegate.
DELETE FROM vendita
WHERE id_prodotto = 1;

# Poi elimino
DELETE FROM prodotto
WHERE id_prodotto = 1;

#24) Cancellare totalmente tutti i record della tabella dipendente
DELETE FROM dipendente;
SELECT * FROM dipendente; #verifica

#25) Eliminare totalmente la tabella Cliente
alter table vendita 
drop constraint vendita_id_cliente_fkey;
DROP TABLE cliente;

#elimino la colonna id_cliente in vendita
alter table vendita 
drop column id_cliente; 
#26) Effettua ER di tutte le tabelle coinvolte nelle relazioni e specifica perché
'''
Quattro tabelle: DIPARTIMENTO, DIPENDENTE, PRODOTTO e VENDITA.
Le tabelle sono collegate attraverso relazioni uno a molti (1:N). 
Un dipartimento può avere più dipendenti, un dipendente può effettuare più vendite e un prodotto può essere presente in più vendite.
Ho utilizzato le chiavi primarie per identificare univocamente ogni record e le chiavi esterne per collegare correttamente le tabelle.
Ho inoltre utilizzato ON DELETE CASCADE per eliminare automaticamente i dipendenti collegati a un dipartimento cancellato, ON DELETE SET NULL 
per conservare le vendite quando viene eliminato un dipendente e ON DELETE RESTRICT per impedire l'eliminazione di prodotti associati a vendite.
'''
