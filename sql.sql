-- Create Database
CREATE DATABASE IF NOT EXISTS LGC CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE LGC;

-- Drop existing tables if they exist (for clean install)
DROP TABLE IF EXISTS Personnel;
DROP TABLE IF EXISTS Roles;

-- Create Roles table
CREATE TABLE Roles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    role_name VARCHAR(50) NOT NULL UNIQUE,
    description VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_role_name (role_name)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Insert default roles
INSERT INTO Roles (role_name, description) VALUES
('admin', 'Administrator with full system access'),
('supervisor', 'Supervisor with management access'),
('technicien', 'Technician with operational access'),
('receptionniste', 'Receptionist with limited access');

-- Create Personnel table
CREATE TABLE Personnel (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL COMMENT 'Hashed password using bcrypt',
    full_name VARCHAR(200) NOT NULL,
    email VARCHAR(150) UNIQUE,
    phone VARCHAR(20),
    role_type INT NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    last_login TIMESTAMP NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    -- Foreign key constraint
    CONSTRAINT fk_personnel_role 
        FOREIGN KEY (role_type) 
        REFERENCES Roles(id) 
        ON DELETE RESTRICT 
        ON UPDATE CASCADE,
    
    -- Indexes for performance
    INDEX idx_username (username),
    INDEX idx_email (email),
    INDEX idx_role_type (role_type),
    INDEX idx_is_active (is_active)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Insert test users (password for all: password123)
-- Hashed password: $2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYqPdPz.GRu
INSERT INTO Personnel (username, password, full_name, email, phone, role_type, is_active) VALUES
('admin', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYqPdPz.GRu', 'Admin User', 'admin@lgc.com', '0123456789', 1, TRUE),
('supervisor1', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYqPdPz.GRu', 'Supervisor One', 'supervisor@lgc.com', '0123456788', 2, TRUE),
('tech1', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYqPdPz.GRu', 'Technician One', 'tech1@lgc.com', '0123456787', 3, TRUE),
('reception1', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYqPdPz.GRu', 'Receptionist One', 'reception@lgc.com', '0123456786', 4, TRUE);

-- Verify data
SELECT 
    p.id,
    p.username,
    p.full_name,
    p.email,
    r.role_name,
    p.is_active,
    p.created_at
FROM Personnel p
INNER JOIN Roles r ON p.role_type = r.id;