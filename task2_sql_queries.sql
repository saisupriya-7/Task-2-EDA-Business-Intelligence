SELECT * FROM dataset;

SELECT COUNT(*) AS Total_Customers
FROM dataset;

SELECT AVG(Salary) AS Average_Salary
FROM dataset;

SELECT MAX(Salary) AS Highest_Salary
FROM dataset;

SELECT MIN(Salary) AS Lowest_Salary
FROM dataset;

SELECT City, COUNT(*) AS Total_Customers
FROM dataset
GROUP BY City;

SELECT Age, Salary
FROM dataset
ORDER BY Salary DESC;