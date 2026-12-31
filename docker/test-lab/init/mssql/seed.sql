IF DB_ID('loja_teste') IS NULL CREATE DATABASE loja_teste;
GO
USE loja_teste;
GO
IF OBJECT_ID('dbo.clientes','U') IS NULL
BEGIN
CREATE TABLE clientes(id INT IDENTITY(1,1) PRIMARY KEY,nome NVARCHAR(120),cidade NVARCHAR(80));
INSERT INTO clientes(nome,cidade) VALUES (N'Ana Souza',N'Porto Alegre'),(N'Bruno Silva',N'Santa Maria');
END;
GO
