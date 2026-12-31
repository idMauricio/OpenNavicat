USE loja_teste;
CREATE TABLE clientes (id INT AUTO_INCREMENT PRIMARY KEY,nome VARCHAR(120),email VARCHAR(160) UNIQUE,cidade VARCHAR(80));
CREATE TABLE produtos (id INT AUTO_INCREMENT PRIMARY KEY,nome VARCHAR(120),preco DECIMAL(10,2),estoque INT);
CREATE TABLE pedidos (id INT AUTO_INCREMENT PRIMARY KEY,cliente_id INT,data_pedido DATE,status VARCHAR(30),FOREIGN KEY (cliente_id) REFERENCES clientes(id));
INSERT INTO clientes(nome,email,cidade) VALUES ('Ana Souza','ana@exemplo.test','Porto Alegre'),('Bruno Silva','bruno@exemplo.test','Santa Maria'),('Carla Oliveira','carla@exemplo.test','Júlio de Castilhos');
INSERT INTO produtos(nome,preco,estoque) VALUES ('Teclado Mecânico',249.90,30),('Mouse Gamer',119.50,50),('SSD 1TB',399.00,20);
INSERT INTO pedidos(cliente_id,data_pedido,status) VALUES (1,'2026-12-01','pago'),(2,'2026-12-03','pendente'),(3,'2026-12-10','enviado');
CREATE VIEW vw_pedidos AS SELECT p.id,c.nome,p.data_pedido,p.status FROM pedidos p JOIN clientes c ON c.id=p.cliente_id;
