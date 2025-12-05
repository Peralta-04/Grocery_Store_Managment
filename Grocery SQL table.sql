CREATE TABLE Stocks (
  S_no INTEGER PRIMARY KEY,
  Product_ID INTEGER NOT NULL,
  Product_Name TEXT NOT NULL,
  Price INTEGER NOT NULL,
  Quantity INTEGER NOT NULL,
  Category TEXT NOT NULL
);

INSERT INTO Stocks VALUES (1, '012', 'Apple', 250, 220, 'Fruits');
INSERT INTO Stocks VALUES (2, '056', 'Oranges', 250, 70, 'Fruits');
INSERT INTO Stocks VALUES (3, '512', 'Bananas', 250, 30, 'Fruits');
INSERT INTO Stocks VALUES (4, '568', 'Lettuce', 150, 220, 'Vegetables');
INSERT INTO Stocks VALUES (5, '752', 'Tomatoes', 400, 100, 'Vegetables');
INSERT INTO Stocks VALUES (6, '156', 'Potatoes', 400, 30, 'Vegetables');
INSERT INTO Stocks VALUES (7, '128', 'Carrots', 300, 50, 'Vegetables');
INSERT INTO Stocks VALUES (8, '278', 'Milk', 500, 30, 'Dairy');
INSERT INTO Stocks VALUES (9, '878', 'Cheese', 200, 40, 'Dairy');
INSERT INTO Stocks VALUES (10, '543', 'Yogurt', 100, 35, 'Dairy');
INSERT INTO Stocks VALUES (11, '456', 'Curd', 200, 30, 'Dairy');
INSERT INTO Stocks VALUES (12, '768', 'Butter', 150, 30, 'Dairy');
INSERT INTO Stocks VALUES (13, '493', 'Egg', 500, 8, 'Egg');
INSERT INTO Stocks VALUES (14, '798', 'Chicken', 70, 350, 'Meat');
INSERT INTO Stocks VALUES (15, '787', 'Mutton', 60, 400, 'Meat');
INSERT INTO Stocks VALUES (16, '219', 'Beef', 40, 500, 'Meat');
INSERT INTO Stocks VALUES (17, '087', 'Pork', 30, 500, 'Meat');
INSERT INTO Stocks VALUES (18, '576', 'Fish', 70, 200, 'Seafood');
INSERT INTO Stocks VALUES (19, '678', 'Crab', 40, 100, 'Seafood');
INSERT INTO Stocks VALUES (20, '268','Bread', 100, 1.99, 'Grains');
INSERT INTO Stocks VALUES (21, '261','Rice', 50, 2.99, 'Grains');
INSERT INTO Stocks VALUES (22, '837','Pasta', 200, 0.99, 'Grains');
INSERT INTO Stocks VALUES (23, '578','Soup', 100, 1.99, 'Canned Goods');
INSERT INTO Stocks VALUES (24, '990','Spaghetti Sauce', 50, 2.99, 'Canned Goods');
INSERT INTO Stocks VALUES (25, '890','Tuna', 200, 3.99, 'Canned Goods');
INSERT INTO Stocks VALUES (26, '673','Chicken Breast', 100, 5.99, 'Meat');
INSERT INTO Stocks VALUES (27, '872','Beef Steak', 50, 7.99, 'Meat');
INSERT INTO Stocks VALUES (28, '720','Salmon', 200, 9.99, 'Fish');
INSERT INTO Stocks VALUES (29, '895','Tuna Salad', 100, 3.99, 'Sandwiches');
INSERT INTO Stocks VALUES (30, '876','Ham and Cheese Sandwich', 50, 4.99, 'Sandwiches');
INSERT INTO Stocks VALUES (31, '264','Grilled Cheese Sandwich', 200, 5.99, 'Sandwiches');
INSERT INTO Stocks VALUES (32, '867','Water', 100, 1.99, 'Drinks');
INSERT INTO Stocks VALUES (33, '767','Soda', 50, 2.99, 'Drinks');
INSERT INTO Stocks VALUES (34, '123','Juice', 200, 0.99, 'Drinks');
INSERT INTO Stocks VALUES (35, '456','Beer', 100, 4.99, 'Alcohol');
INSERT INTO Stocks VALUES (36, '789','Wine', 50, 5.99, 'Alcohol');
INSERT INTO Stocks VALUES (37, '780','Spirits', 200, 7.99, 'Alcohol');

select * from Stocks;