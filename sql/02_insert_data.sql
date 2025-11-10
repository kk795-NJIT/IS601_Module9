-- =====================================================
-- SQL Script: Insert Sample Data
-- =====================================================
-- This script inserts sample data into users and 
-- calculations tables.
-- =====================================================

-- Insert sample users
INSERT INTO users (username, email) 
VALUES 
    ('alice', 'alice@example.com'), 
    ('bob', 'bob@example.com');

-- Verify users were inserted
SELECT * FROM users;

-- Insert sample calculations
INSERT INTO calculations (operation, operand_a, operand_b, result, user_id)
VALUES
    ('add', 2, 3, 5, 1),
    ('divide', 10, 2, 5, 1),
    ('multiply', 4, 5, 20, 2);

-- Verify calculations were inserted
SELECT * FROM calculations;

-- Show success message
SELECT 'Sample data inserted successfully!' AS status;
