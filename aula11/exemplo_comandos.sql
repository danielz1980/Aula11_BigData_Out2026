CREATE DATABASE bd_aula11_out2026;

USE bd_aula11_out2026;

system cls  -- Limpa a tela do console

SHOW TABLES;

CREATE TABLE tb_produtos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    produto VARCHAR(255),
    preco DECIMAL(10, 2),
    vendidos INT
);

-- C:\Users\daniel.massi\OneDrive - SENAC RIO\Documentos\ALGORITMOS\AULA_11\APOIO

LOAD DATA INFILE 'C:\\Users\\daniel.massi\\OneDrive - SENAC RIO\\Documentos\\ALGORITMOS\\AULA_11\\APOIO\\base1.csv'  -- caminho do arquivo CSV base1.csv 
INTO TABLE tb_produtos       -- nome da tabela que será inserido os dados
FIELDS TERMINATED BY ';'     -- define o caractere, que separa as colunas no CSV
OPTIONALLY ENCLOSED BY '"'   -- define que os textos estão entre aspas, se aparecer um nome com vígula, ele não confunde
LINES TERMINATED BY '\n'     -- define a quebra de linha utilizada no arquivo
IGNORE 1 ROWS                -- ignora a primeira linha do arquivo
(produto, preco, vendidos)  -- colunas da tabela que receberão os dados do CSV
;

SELECT * FROM tb_produtos;