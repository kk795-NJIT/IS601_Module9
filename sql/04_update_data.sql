-- =====================================================
-- SQL Script: Update Records
-- =====================================================
-- This script demonstrates how to update existing
-- records in the database.
-- =====================================================

-- Before update: Show the current data
SELECT * FROM calculations WHERE id = 1;

-- Update the result of calculation with id = 1
UPDATE calculations
SET result = 6
WHERE id = 1;

-- After update: Verify the change
SELECT * FROM calculations WHERE id = 1;

-- Example: Update a user's email
UPDATE users
SET email = 'alice.updated@example.com'
WHERE username = 'alice';

-- Verify user update
SELECT * FROM users WHERE username = 'alice';

-- Show success message
SELECT 'Records updated successfully!' AS status;
