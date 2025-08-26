-- ============================================== second commit stash APPLIED
-- ANALISIS BASICO NORTHWIND
-- ==============================================
-- Estas consultas exploran y responden preguntas
-- comunes de negocio sobre ventas, productos y clientes.
-- ==============================================

-- 1) ¿Cuántos productos existen en la base?
SELECT COUNT(*) AS total_productos
FROM Products;

-- 2) ¿Cuántos pedidos se hicieron en 1997?
SELECT COUNT(*) AS pedidos_1997
FROM Orders
WHERE OrderDate LIKE '1997-%';

-- 3) Top 5 productos más vendidos por cantidad de unidades
SELECT p.ProductName,
       SUM(od.Quantity) AS total_unidades
FROM [Order Details] od
JOIN Products p ON od.ProductID = p.ProductID
GROUP BY p.ProductName
ORDER BY total_unidades DESC
LIMIT 5;

-- 4) Top 5 clientes que más han gastado (en $)
SELECT c.CustomerID,
       c.CompanyName,
       ROUND(SUM(od.UnitPrice * od.Quantity * (1 - od.Discount)), 2) AS total_gastado
FROM Orders o
JOIN Customers c ON o.CustomerID = c.CustomerID
JOIN [Order Details] od ON o.OrderID = od.OrderID
GROUP BY c.CustomerID, c.CompanyName
ORDER BY total_gastado DESC
LIMIT 5;

-- 5) Ingresos mensuales totales (para ver estacionalidad de ventas)
SELECT strftime('%Y-%m', o.OrderDate) AS mes,
       ROUND(SUM(od.UnitPrice * od.Quantity * (1 - od.Discount)), 2) AS ingresos
FROM Orders o
JOIN [Order Details] od ON o.OrderID = od.OrderID
GROUP BY mes
ORDER BY mes;
