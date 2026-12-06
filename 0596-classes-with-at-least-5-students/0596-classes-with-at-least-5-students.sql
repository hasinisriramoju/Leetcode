# Write your MySQL query statement below
select class from courses 
GROUP BY class
Having  count(student)>=5;