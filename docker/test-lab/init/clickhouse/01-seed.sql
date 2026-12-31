CREATE DATABASE IF NOT EXISTS loja_teste;
CREATE TABLE IF NOT EXISTS loja_teste.vendas (id UInt32,cliente String,produto String,valor Decimal(10,2),data Date) ENGINE=MergeTree ORDER BY (data,id);
INSERT INTO loja_teste.vendas VALUES (1,'Ana Souza','Teclado Mecânico',249.90,'2026-12-01'),(2,'Bruno Silva','SSD 1TB',399.00,'2026-12-03');
