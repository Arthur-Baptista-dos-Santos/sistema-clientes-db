-- Script de inicialização do banco MySQL

-- Criar banco de produção
CREATE DATABASE IF NOT EXISTS seguros_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- Criar banco de testes
CREATE DATABASE IF NOT EXISTS seguros_test_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE seguros_db;

-- Tabela de Clientes
CREATE TABLE IF NOT EXISTS clientes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    cpf VARCHAR(14) UNIQUE NOT NULL,
    nome VARCHAR(200) NOT NULL,
    email VARCHAR(200) NOT NULL,
    telefone VARCHAR(20) NOT NULL,
    data_nascimento DATE NOT NULL,
    endereco TEXT NOT NULL,
    data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ativo BOOLEAN DEFAULT TRUE,
    INDEX idx_cpf (cpf),
    INDEX idx_nome (nome),
    INDEX idx_ativo (ativo)
);

-- Tabela de Tipos de Seguro
CREATE TABLE IF NOT EXISTS tipos_seguro (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) UNIQUE NOT NULL,
    descricao TEXT,
    ativo BOOLEAN DEFAULT TRUE
);

-- Tabela de Apólices
CREATE TABLE IF NOT EXISTS apolices (
    id INT AUTO_INCREMENT PRIMARY KEY,
    numero_apolice VARCHAR(50) UNIQUE NOT NULL,
    cliente_id INT NOT NULL,
    tipo_seguro_id INT NOT NULL,
    valor_cobertura DECIMAL(15, 2) NOT NULL,
    valor_premio DECIMAL(15, 2) NOT NULL,
    data_inicio DATE NOT NULL,
    data_fim DATE NOT NULL,
    status ENUM('ativa', 'cancelada', 'expirada', 'suspensa') DEFAULT 'ativa',
    data_emissao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (cliente_id) REFERENCES clientes(id),
    FOREIGN KEY (tipo_seguro_id) REFERENCES tipos_seguro(id),
    INDEX idx_numero_apolice (numero_apolice),
    INDEX idx_cliente (cliente_id),
    INDEX idx_status (status)
);

-- Tabela de Sinistros
CREATE TABLE IF NOT EXISTS sinistros (
    id INT AUTO_INCREMENT PRIMARY KEY,
    numero_sinistro VARCHAR(50) UNIQUE NOT NULL,
    apolice_id INT NOT NULL,
    data_ocorrencia DATE NOT NULL,
    descricao TEXT NOT NULL,
    valor_estimado DECIMAL(15, 2),
    valor_indenizado DECIMAL(15, 2),
    status ENUM('aberto', 'em_analise', 'aprovado', 'rejeitado', 'pago') DEFAULT 'aberto',
    data_abertura TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    data_fechamento TIMESTAMP NULL,
    FOREIGN KEY (apolice_id) REFERENCES apolices(id),
    INDEX idx_numero_sinistro (numero_sinistro),
    INDEX idx_apolice (apolice_id),
    INDEX idx_status (status)
);

-- Tabela de Usuários
CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    senha_hash VARCHAR(255) NOT NULL,
    nome_completo VARCHAR(200) NOT NULL,
    email VARCHAR(200) UNIQUE NOT NULL,
    papel ENUM('admin', 'operador', 'analista') DEFAULT 'operador',
    ativo BOOLEAN DEFAULT TRUE,
    data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    ultimo_acesso TIMESTAMP NULL,
    INDEX idx_username (username),
    INDEX idx_email (email)
);

-- Inserir tipos de seguro padrão
INSERT INTO tipos_seguro (nome, descricao) VALUES
    ('Auto', 'Seguro para veículos automotores'),
    ('Residencial', 'Seguro para residências e conteúdo'),
    ('Vida', 'Seguro de vida individual'),
    ('Saúde', 'Seguro de assistência médica'),
    ('Empresarial', 'Seguro para empresas e estabelecimentos')
ON DUPLICATE KEY UPDATE nome = nome;

-- Replicar estrutura para banco de testes
USE seguros_test_db;

CREATE TABLE IF NOT EXISTS clientes LIKE seguros_db.clientes;
CREATE TABLE IF NOT EXISTS tipos_seguro LIKE seguros_db.tipos_seguro;
CREATE TABLE IF NOT EXISTS apolices LIKE seguros_db.apolices;
CREATE TABLE IF NOT EXISTS sinistros LIKE seguros_db.sinistros;
CREATE TABLE IF NOT EXISTS usuarios LIKE seguros_db.usuarios;

INSERT INTO tipos_seguro SELECT * FROM seguros_db.tipos_seguro;