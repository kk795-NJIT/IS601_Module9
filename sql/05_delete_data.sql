-- =====================================================
-- SQL Script: Delete Records
-- =====================================================
-- This script demonstrates how to delete records
-- from the database.
-- =====================================================

-- Before deletion: Show all calculations
SELECT * FROM calculations;

-- Delete a specific calculation record
DELETE FROM calculations
WHERE id = 2;

-- After deletion: Verify the deletion
SELECT * FROM calculations;

-- Example: Delete all calculations for a specific operation
-- Uncomment the following to test:
-- DELETE FROM calculations
-- WHERE operation = 'multiply';

-- Verify remaining calculations
SELECT * FROM calculations;

-- Show success message
SELECT 'Record(s) deleted successfully!' AS status;

-- Note: Due to CASCADE constraint, deleting a user will also delete their calculations
-- Example (DO NOT RUN unless you want to delete user and their data):
-- DELETE FROM users WHERE username = 'bob';
