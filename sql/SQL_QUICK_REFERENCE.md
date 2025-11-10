# SQL Quick Reference Guide

## All SQL Commands for Module 9 Assignment

This file contains all SQL commands in one place for easy copy-paste into pgAdmin.

---

## Step A: Create Tables

```sql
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
```

---

## Step B: Insert Records

```sql
-- Insert sample users
INSERT INTO users (username, email) 
VALUES 
    ('alice', 'alice@example.com'), 
    ('bob', 'bob@example.com');

-- Insert sample calculations
INSERT INTO calculations (operation, operand_a, operand_b, result, user_id)
VALUES
    ('add', 2, 3, 5, 1),
    ('divide', 10, 2, 5, 1),
    ('multiply', 4, 5, 20, 2);
```

---

## Step C: Query Data

```sql
-- Retrieve all users
SELECT * FROM users;

-- Retrieve all calculations
SELECT * FROM calculations;

-- Join users and calculations (demonstrates one-to-many relationship)
SELECT 
    u.username, 
    c.operation, 
    c.operand_a, 
    c.operand_b, 
    c.result
FROM calculations c
JOIN users u ON c.user_id = u.id;
```

---

## Step D: Update a Record

```sql
-- View before update
SELECT * FROM calculations WHERE id = 1;

-- Perform update
UPDATE calculations
SET result = 6
WHERE id = 1;

-- Verify update
SELECT * FROM calculations WHERE id = 1;
```

---

## Step E: Delete a Record

```sql
-- View before deletion
SELECT * FROM calculations;

-- Perform deletion
DELETE FROM calculations WHERE id = 2;

-- Verify deletion
SELECT * FROM calculations;
```

---

## Additional Useful Queries

```sql
-- Count calculations per user
SELECT 
    u.username,
    COUNT(c.id) AS calculation_count
FROM users u
LEFT JOIN calculations c ON u.id = c.user_id
GROUP BY u.username;

-- Get all calculations for a specific user
SELECT 
    c.operation,
    c.operand_a,
    c.operand_b,
    c.result,
    c.timestamp
FROM calculations c
JOIN users u ON c.user_id = u.id
WHERE u.username = 'alice';

-- View table structure
SELECT 
    column_name, 
    data_type, 
    character_maximum_length,
    is_nullable
FROM information_schema.columns
WHERE table_name = 'users';

-- View foreign key constraints
SELECT
    tc.constraint_name,
    tc.table_name,
    kcu.column_name,
    ccu.table_name AS foreign_table_name,
    ccu.column_name AS foreign_column_name
FROM information_schema.table_constraints AS tc
JOIN information_schema.key_column_usage AS kcu
    ON tc.constraint_name = kcu.constraint_name
JOIN information_schema.constraint_column_usage AS ccu
    ON ccu.constraint_name = tc.constraint_name
WHERE tc.constraint_type = 'FOREIGN KEY';
```

---

## Reset Database (Start Fresh)

```sql
-- Drop tables (use with caution!)
DROP TABLE IF EXISTS calculations CASCADE;
DROP TABLE IF EXISTS users CASCADE;

-- Then recreate tables using the CREATE TABLE commands above
```

---

## Key Concepts Demonstrated

1. **Primary Keys**: `id SERIAL PRIMARY KEY` - Auto-incrementing unique identifier
2. **Foreign Keys**: `FOREIGN KEY (user_id) REFERENCES users(id)` - Links tables together
3. **CASCADE Delete**: `ON DELETE CASCADE` - Automatically deletes related records
4. **One-to-Many Relationship**: One user can have many calculations
5. **JOIN Operations**: Combining data from multiple related tables
6. **CRUD Operations**: Create, Read, Update, Delete
