CREATE TABLE IF NOT EXISTS products(sku text primary key,product_name text,price_b2c numeric,price_b2b numeric,active boolean);
CREATE TABLE IF NOT EXISTS stocks(sku text primary key references products(sku),physical_stock int,reserved_stock int,available_stock int);
CREATE TABLE IF NOT EXISTS orders(order_id text primary key,customer_id text,sku text,quantity int,status text,payment_status text);
CREATE TABLE IF NOT EXISTS sav_cases(case_id text primary key,customer_id text,subject text,status text);
INSERT INTO products VALUES
('OC-88421','Caméra intérieure Connect One',79.90,72.00,true),
('OC-88436','Capteur ouverture SmartDoor',29.90,24.50,true),
('OC-77102','Hub domotique HomeLink',119.00,109.00,true),
('OC-55218','Clavier compact ProKey',59.90,64.90,true),
('OC-33008','Prise connectée MiniPlug',19.90,16.90,true),
('OC-91200','Routeur OfficeMesh',149.00,132.00,true)
ON CONFLICT DO NOTHING;
INSERT INTO stocks VALUES
('OC-88421',38,12,26),('OC-88436',22,8,14),('OC-77102',18,3,15),('OC-55218',24,4,20),('OC-33008',54,11,43),('OC-91200',14,5,9)
ON CONFLICT DO NOTHING;
INSERT INTO orders VALUES
('O-260801-001','C-1001','OC-88421',1,'SHIPPED','PAID'),
('O-260802-003','C-1044','OC-55218',5,'CONFIRMED','ACCOUNT_OK')
ON CONFLICT DO NOTHING;
INSERT INTO sav_cases VALUES
('SAV-001','C-1001','Colis non reçu','OPEN'),
('SAV-002','C-1010','Retour produit','IN_PROGRESS')
ON CONFLICT DO NOTHING;
