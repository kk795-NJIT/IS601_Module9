-- =====================================================
-- SQL Script: Query Data
-- =====================================================
-- This script demonstrates various queries to retrieve
-- and analyze data from the database.
-- =====================================================

-- Query 1: Retrieve all users
SELECT * FROM users;

-- Query 2: Retrieve all calculations
SELECT * FROM calculations;

-- Query 3: Join users and calculations
-- This demonstrates the one-to-many relationship between users and calculations
SELECT 
    u.username, 
    c.operation, 
    c.operand_a, 
    c.operand_b, 
    c.result,
    c.timestamp
FROM calculations c
JOIN users u ON c.user_id = u.id
ORDER BY c.timestamp DESC;

-- Query 4: Count calculations per user
SELECT 
    u.username,
    COUNT(c.id) AS calculation_count
FROM users u
LEFT JOIN calculations c ON u.id = c.user_id
GROUP BY u.username;

-- Query 5: Get calculations for a specific user
SELECT 
    c.operation,
    c.operand_a,
    c.operand_b,
    c.result,
    c.timestamp
FROM calculations c
JOIN users u ON c.user_id = u.id
WHERE u.username = 'alice';
