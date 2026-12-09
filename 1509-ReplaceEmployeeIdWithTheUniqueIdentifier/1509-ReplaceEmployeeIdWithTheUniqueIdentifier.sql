-- Last updated: 12/9/2026, 10:51:50 AM
# Write your MySQL query statement below
SELECT unique_id, name
FROM Employees e
LEFT JOIN EmployeeUNI eu
    ON e.id = eu.id;