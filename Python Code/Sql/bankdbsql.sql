-- DROP table UsersLogin;
-- DROP table GroupNames;
-- DROP table MasterAccounts;
-- DROP table Transactions;

-- update UsersLogin set ID = 1 where userName="Jashan_100";
-- ALTER TABLE UsersLogin AUTO_INCREMENT = 1;

-- ALTER TABLE Transactions ADD COLUMN OpBalance DECIMAL(10,2);

-- DELETE FROM UserAccounts WHERE ID = 3;
-- ALTER TABLE UserAccounts AUTO_INCREMENT = 2;

-- DELETE FROM MasterAccounts WHERE ID = 2;
-- ALTER TABLE MasterAccounts AUTO_INCREMENT = 1;

-- UPDATE MasterAccounts SET CompanyName = "ATLAS" WHERE ID = 1;
-- UPDATE MasterAccounts SET PrintName = "ATLAS" WHERE ID = 1;
-- UPDATE MasterAccounts SET GroupName = "Cash-in-Hand" WHERE ID = 3;

-- UPDATE MasterAccounts SET ClBalance = "600000" WHERE ID = 1;
-- UPDATE MasterAccounts SET ClBalance = "300000" WHERE ID = 3;

-- UPDATE GroupNames SET GroupName = "Cash-in-Hand" WHERE ID = 3;

DELETE FROM Transactions WHERE ID = 7;
DELETE FROM Transactions WHERE ID = 8;
ALTER TABLE Transactions AUTO_INCREMENT = 6;

select * from UsersLogin;
select * from GroupNames;
select * from MasterAccounts;
select * from Transactions;









