CREATE TABLE admin (
	id_admin serial PRIMARY KEY,
	nama_admin varchar(30) NOT NULL,
	no_telp_admin varchar(12) NOT NULL UNIQUE,
	email_admin varchar(40) NOT NULL UNIQUE,
	password_admin varchar(8) NOT NULL
);

INSERT INTO admin (nama_admin, no_telp_admin, email_admin, password_admin)
VALUES ('Diana Kamila', '085735223145', 'dianakamila@gmail.com', 'diana123'),
('Naila Azwa', '087352198378', 'nailaazwf@gmail.com', 'azwa331'),
('Kania Rahma', '081380876361', 'kaniarahma3@gmail.com', 'kaniyeah');


CREATE TABLE pelanggan (
	id_pelanggan serial PRIMARY KEY,
	nama_pelanggan varchar(50) NOT NULL,
	email_pelanggan varchar(30) NOT NULL UNIQUE,
	password_pelanggan varchar(8) NOT NULL
);

INSERT INTO pelanggan (nama_pelanggan, email_pelanggan, password_pelanggan)
VALUES ('Andini Mustikasari', 'andinimustikasari23@gmail.com', 'nakcanci'),
('Septiana Indah', 'sptianandh@gmail.com', 'indah991'),
('Nurhayati Bahjatiningrum', 'belledouces1@gmail.com', 'ilumie'),
('Yogi Bagus Julianto', 'yogi25@gmail.com', 'yogibgs'),
('Sinta Bella', 'sintagemaz5@gmail.com', 'ssinta2'),
('Naura Galuh', 'nauraaaglh@gmail.com', 'naurag8'),
('Cinta Laura', 'cintalauraa@gmail.com', 'bismilah'),
('Alvina Putri', 'vnalvn0@gmil.com', 'pwvina90'),
('Anggun Aulia', 'anggunauliar@gmail.com', 'gunny999'),
('Etlyn Ringga', 'zombieyz33@gmail.com', 'sulitzpw');

CREATE TABLE jadwal_shift (
	id_jadwal serial PRIMARY KEY,
	hari varchar(10) NOT NULL,
	jam_mulai time NOT NULL,
	jam_selesai time NOT NULL
);

INSERT INTO jadwal_shift (hari, jam_mulai, jam_selesai)
VALUES ('Senin1', '09:00:00', '15:00:00'),
('Senin2', '15:00:00', '21:00:00'),
('Senin3', '21:00:00', '03:00:00'),
('Selasa1', '09:00:00', '15:00:00'),
('Selasa2', '15:00:00', '21:00:00'),
('Selasa3', '21:00:00', '03:00:00'),
('Rabu1', '09:00:00', '15:00:00'),
('Rabu2', '15:00:00', '21:00:00'),
('Rabu3', '21:00:00', '03:00:00'),
('Kamis1', '09:00:00', '15:00:00'),
('Kamis2', '15:00:00', '21:00:00'),
('Kamis3', '21:00:00', '03:00:00'),
('Jumat1', '09:00:00', '15:00:00'),
('Jumat2', '15:00:00', '21:00:00'),
('Jumat3', '21:00:00', '03:00:00'),
('Sabtu1', '09:00:00', '15:00:00'),
('Sabtu2', '15:00:00', '21:00:00'),
('Sabtu3', '21:00:00', '03:00:00'),
('Minggu1', '09:00:00', '15:00:00'),
('Minggu2', '15:00:00', '21:00:00'),
('Minggu3', '21:00:00', '03:00:00');


CREATE TABLE detail_shift (
	id_jadwal integer REFERENCES jadwal_shift(id_jadwal),
	id_admin integer REFERENCES admin(id_admin)
);

INSERT INTO detail_shift (id_jadwal, id_admin)
VALUES (1, 1),
(1, 2),
(2, 2),
(2, 3),
(3, 3),
(3, 1),
(4, 1),
(4, 2),
(5, 2),
(5, 3),
(6, 3),
(6, 1),
(7, 1),
(7, 2),
(8, 2),
(8, 3),
(9, 3),
(9, 1),
(10, 1),
(10, 2),
(11, 2),
(11, 3),
(12, 3),
(12, 1),
(13, 1),
(13, 2),
(14, 2),
(14, 3),
(15, 3),
(15, 1),
(16, 1),
(16, 2),
(17, 2),
(17, 3),
(18, 3),
(18, 1),
(19, 1),
(19, 2),
(20, 2),
(20, 3),
(21, 3),
(21, 1);


CREATE TABLE metode_pembayaran (
	id_metode_pembayaran serial PRIMARY KEY,
	nama_metode varchar(10) NOT NULL UNIQUE
);

INSERT INTO metode_pembayaran (nama_metode)
VALUES ('QRIS'), ('Cash');


CREATE TABLE meja (
	id_meja serial PRIMARY KEY,
	nomor_meja varchar(2) NOT NULL UNIQUE,
	kapasitas integer NOT NULL
);

INSERT INTO meja (nomor_meja, kapasitas)
VALUES ('01', 4),
('02', 4),
('03', 4),
('04', 4),
('05', 6),
('06', 6),
('07', 6),
('08', 6),
('09', 8),
('10', 8),
('11', 10),
('12', 20);

CREATE TYPE status_pesanan AS ENUM ('in queue', 'in process', 'finish');

CREATE TABLE pesanan (
	id_pesanan serial PRIMARY KEY,
	tanggal_transaksi TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
	id_pelanggan integer REFERENCES pelanggan(id_pelanggan),
	id_meja integer REFERENCES meja(id_meja),
	status_pesanan status_pesanan DEFAULT 'in queue'
);


INSERT INTO pesanan (id_pelanggan, id_meja, status_pesanan)
VALUES (1, 2, 'finish'),
(2, 4, 'finish'),
(3, 7, 'finish'),
(4, 12, 'finish'),
(5, 10, 'finish'),
(6, 1, 'finish'),
(7, 3, 'finish'),
(8, 8, 'finish'),
(9, 5, 'finish'),
(10, 11, 'finish'); 


ALTER TABLE pesanan DROP COLUMN id_metode_pembayaran;

CREATE TABLE jenis_menu (
	id_jenis_menu serial PRIMARY KEY,
	nama_jenis_menu varchar(10) NOT NULL
);

INSERT INTO jenis_menu (nama_jenis_menu)
VALUES ('Coffee'), ('Milk Based'), ('Signature'), ('Sprinkle');


CREATE TABLE menu (
	id_menu serial PRIMARY KEY,
	nama_menu varchar(50) NOT NULL UNIQUE,
	harga integer NOT NULL,
	id_jenis_menu integer REFERENCES jenis_menu(id_jenis_menu),
	is_deleted BOOLEAN DEFAULT FALSE
);

INSERT INTO menu (nama_menu, harga, id_jenis_menu)
VALUES ('Es Kopi Susu Popcorn', 14000, 1),
('Es Kopi Susu Karamel', 14000, 1),
('Es Kopi Susu Hazelnut', 14000, 1),
('Es Kopi Susu Pisang', 14000, 1),
('Americano', 14000, 1),
('Chocomint', 17000, 2),
('Choco Tiramisu', 18000, 2),
('Choco Hazelnut', 18000, 2),
('Chocomatcha', 17000, 2),
('Chocoberry', 17000, 2),
('Rekopi Basic Signature', 16000, 3),
('The Incredible Hulk', 16000, 3),
('Choco Oreo', 18000, 3),
('Choco Banana', 18000, 3),
('Blue Sakura', 18000, 3),
('Sprinkle Sakura', 14000, 4),
('Passion Fruit', 14000, 4),
('Manggo', 14000, 4),
('Lemon', 14000, 4),
('Pride of Ice', 16000, 4);

select * from meja

CREATE TABLE detail_pesanan (
	id_detail_pesanan serial PRIMARY KEY,
	jumlah integer NOT NULL,
	id_pesanan integer REFERENCES pesanan(id_pesanan),
	id_menu integer REFERENCES menu(id_menu)
);

INSERT INTO detail_pesanan (jumlah, id_pesanan, id_menu)
VALUES (1, 1, 5),
(1, 2, 11),
(2, 3, 1),
(1, 4, 19),
(1, 5, 17),
(2, 6, 2),
(1, 7, 4),
(1, 8, 20),
(1, 9, 13),
(2, 10, 16);

SELECT pesanan.tanggal_transaksi, pesanan.id_pesanan, pelanggan.nama_pelanggan, pesanan.id_meja, pesanan.status_pesanan FROM pesanan JOIN pelanggan ON pesanan.id_pelanggan = pelanggan.id_pelanggan

select detail_pesanan.id_pesanan, menu.nama_menu, detail_pesanan.jumlah, jenis_menu.nama_jenis_menu
from detail_pesanan
join menu on detail_pesanan.id_menu = menu.id_menu
join jenis_menu on menu.id_jenis_menu = jenis_menu.id_jenis_menu
where id_pesanan = 3

select menu.id_menu, menu.nama_menu, menu.harga, jenis_menu.nama_jenis_menu
from menu
join jenis_menu on menu.id_jenis_menu = jenis_menu.id_jenis_menu

ALTER TABLE transaksi ALTER COLUMN id_admin DROP NOT NULL;

select * from pesanan

ALTER TABLE transaksi ADD COLUMN validity BOOLEAN DEFAULT FALSE;

UPDATE transaksi
SET validity = TRUE
-- WHERE id_pesanan = %s;


UPDATE pesanan
SET status_pesanan = 'in process'
WHERE id_pesanan = 12
-- order by id_pesanan
    -- id_admin = 1 -- opsional: untuk mencatat siapa yang validasi


select * from pesanan
order by id_pesanan



SELECT * FROM admin 


WHERE kapasitas >= 4 AND status_occupied = false
ORDER BY kapasitas ASC

ALTER TABLE meja
ADD COLUMN status_occupied BOOLEAN DEFAULT FALSE;

select detail_pesanan.id_detail_pesanan, 
	menu.nama_menu, 
	detail_pesanan.jumlah, 
	pesanan.id_pesanan
from detail_pesanan 
join menu on menu.id_menu = detail_pesanan.id_menu
join pesanan on detail_pesanan.id_pesanan = pesanan.id_pesanan




CREATE TABLE transaksi (
    id_transaksi serial PRIMARY KEY,
    id_pesanan integer REFERENCES pesanan(id_pesanan),
    id_metode_pembayaran integer REFERENCES metode_pembayaran(id_metode_pembayaran),
    id_admin integer REFERENCES admin(id_admin),
    tanggal_transaksi TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    total_harga integer NOT NULL
);

INSERT INTO transaksi (id_pesanan, id_metode_pembayaran, id_admin, total_harga)
VALUES (1, 1, 3, 14000), 
(2, 2, 1, 16000),
(3, 2, 2, 28000),
(4, 1, 1, 14000),
(5, 1, 3, 14000),
(6, 1, 2, 28000),
(7, 2, 3, 14000),
(8, 2, 2, 16000),
(9, 1, 1, 18000),
(10, 2, 2, 28000);
