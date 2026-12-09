-- Last updated: 12/9/2026, 10:51:52 AM
# Write your MySQL query statement below
SELECT name FROM Customer
WHERE referee_id IS NULL OR referee_id != 2;