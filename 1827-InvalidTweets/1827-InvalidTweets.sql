-- Last updated: 12/9/2026, 7:20:30 PM
# Write your MySQL query statement below
SELECT tweet_id FROM Tweets
WHERE CHAR_LENGTH(content) > 15;