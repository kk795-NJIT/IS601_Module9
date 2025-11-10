-- =====================================================
-- SQL Script: Create Tables
-- =====================================================
-- This script creates the users and calculations tables
-- with proper relationships and constraints.
-- =====================================================

-- Create users table
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create calculations table with foreign key relationship
CREATE TABLE calculations (
    id SERIAL PRIMARY KEY,
    operation VARCHAR(20) NOT NULL,
    operand_a FLOAT NOT NULL,
    operand_b FLOAT NOT NULL,
    result FLOAT NOT NULL,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    user_id INTEGER NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Add comments to tables for documentation
COMMENT ON TABLE users IS 'Stores user information for the FastAPI Calculator application';
COMMENT ON TABLE calculations IS 'Stores calculation history with user relationships';

-- Verify tables were created
SELECT 'Tables created successfully!' AS status;
