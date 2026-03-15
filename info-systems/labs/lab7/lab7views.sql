-- Exercise 1:
-- List all products, with barcode and name, and the sale id and quantity for the sales containing
-- that product, if any (products that were never sold should still be listed in your result). Hint:
-- use a left join
SELECT 
    p.barcode, 
    p.pname,
    s.saleid,
    si.quantity
FROM products p
LEFT JOIN saleitems si ON p.barcode = si.barcode
LEFT JOIN sales s ON si.saleid = s.saleid;

-- Exercise 2:
-- Write a SQL statement to create a view called AllProductsSales based on the query in
-- Exercise 1. Run the SQL statement

CREATE VIEW AllProductsSales AS 
SELECT 
    p.barcode, 
    p.pname,
    s.saleid,
    si.quantity
FROM products p
LEFT JOIN saleitems si ON p.barcode = si.barcode
LEFT JOIN sales s ON si.saleid = s.saleid;

-- Exercise 3:
-- A virtual table or view can be used as if it is a table in the database. Now write a SQL query
-- against the AllProductsSales view as if it was a table: select everything from the
-- AllProductsSales, ordered by BarCode and SaleID.
SELECT * FROM ALLPRODUCTSSALES
ORDER BY barcode, saleid;

-- Exercise 4
-- IMPORTANT: The view does not store any data. The data is stored just in the tables used
-- in the definition of a view. When a query that uses AllProductsSales is executed, the system
-- first evaluates the query that defines AllProductsSales, and then performs further evaluation
-- of the query that uses the view.
-- To demonstrate this, do the following:
-- a) Insert a row with value for PName = ‘Chips’ in Products table (use INSERT INTO ...
-- VALUES ...). (You can change the product name to fit your store).

INSERT INTO products VALUES ('99999999991','Chips', 1, 100);

-- b) Execute the query from exercise 3 again. Did the results change? Why?
-- Yes. Additional row was added to the products table, none of this product was
-- sold so s.saleid and si.quantity were NULL

-- Exercise 5
-- Create a view called ProductProfit to show the barcode, the name of the product, and
-- total_profit. total_profit represents the total profit for that product, which is based on the
-- fraction of the product price that represents the profit margin (assume a fixed 10%), and the
-- quantity of products sold (found in the SaleItems table).

CREATE VIEW ProductProfit AS
SELECT 
    p.barcode, 
    p.pname,
    SUM ((p.price * 0.10) * si.quantity) AS total_profit
FROM products p
LEFT JOIN saleitems si ON p.barcode = si.barcode
GROUP BY 
p.barcode, p.pname;

-- Exercise 6
-- Write the SQL query on the ProductProfit view to show the list of products based on total
-- profit in order of highest profit to lowest profit.

SELECT * FROM ProductProfit ORDER BY total_profit DESC;

-- Exercise 7
-- Write the SQL statement to update the total_profit for ‘Bread roll’ to be 10,000, using the
-- view. Use the UPDATE...SET...WHERE clause.
-- Run the query. Does the query succeed? Why?

UPDATE ProductProfit SET total_profit = 10000 WHERE pname = "Bread roll";
-- This does not succeed as the view uses an aggreggate function for the 
-- total_profit, as such we cannot update this.