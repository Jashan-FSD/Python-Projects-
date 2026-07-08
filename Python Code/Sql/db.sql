DROP table UsersLogin;
DROP table UserAccounts;
DROP table Transactions;

create table UsersLogin (ID int AUTO_INCREMENT primary key, userName varchar(20) not null, userPw varchar(70) not null,
	Email varchar(50), UNIQUE (userName));

CREATE TABLE UserAccounts (AccNumber INT UNIQUE, UserName VARCHAR(20), AccCrDate DATE NOT NULL, SavCur VARCHAR(20), 
	FOREIGN KEY (UserName) REFERENCES UsersLogin(userName), Balance INT);

CREATE TABLE Transactions (AccNumber INT, Date DATE NOT NULL, Narration VARCHAR(50), CheqRef VARCHAR(10), WithdrawlAmt INT, DepositAmt INT,
	FOREIGN KEY (AccNumber) REFERENCES UserAccounts(AccNumber));

select * from UsersLogin;
select * from UserAccounts;
select * from Transactions;









