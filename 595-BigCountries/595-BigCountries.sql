-- Last updated: 12/9/2026, 7:00:10 PM
# Write your MySQL query statement below
SELECT name, population, area 
FROM world
WHERE area >= 3000000 OR population >= 25000000;