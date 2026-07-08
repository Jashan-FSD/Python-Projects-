import mysql.connector
from mysql.connector import Error

try:
    # Establishing the connection
    connection = mysql.connector.connect(
        host='127.0.0.1',  # Replace with your host, e.g., "127.0.0.1" or remote server
        database='mysql',
        user='root',  # Replace with your username
        password='xerneas31'  # Replace with your password
    )
    
    if connection.is_connected():
        db_name = connection.database  # Get the name of the connected database
        print(f"Connected to MySQL database: {db_name}")
        
    mycursor = connection.cursor()
    
    # print("\nCreating Table named Customers.....")
    # mycursor.execute("CREATE TABLE customers (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255), address VARCHAR(255))")
    # sql = "INSERT INTO customers (name, address) VALUES (%s, %s)"
    # val = [
    #     ('Peter', 'Lowstreet 4'),
    #     ('Amy', 'Apple st 652'),
    #     ('Hannah', 'Mountain 21'),
    #     ('Michael', 'Valley 345'),
    #     ('Sandy', 'Ocean blvd 2'),
    #     ('Betty', 'Green Grass 1'),
    #     ('Viola', 'Sideway 1633')
    # ]
    # mycursor.executemany(sql, val)
    # connection.commit()
    
    # print("\nCreating Table named Workers.....")
    # mycursor.execute("CREATE TABLE workers (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255), favsport VARCHAR(255) )")
    # sql = "INSERT INTO workers (name, favsport) VALUES (%s, %s)"
    # val = [
    #     ('Peter', 'Badminton'),
    #     ('Amy', 'Table Tennis'),
    #     ('Hannah', 'Chess'),
    #     ('Michael', 'Baseball'),
    #     ('Sandy', 'Cricket'),
    #     ('Betty', 'Acrobatics'),
    #     ('Viola', 'Dancing')
    # ]
    # mycursor.executemany(sql, val)
    # connection.commit()
    
    # mycursor.execute("DELETE FROM customers WHERE id = 15")
    # sql = "ALTER TABLE customers AUTO_INCREMENT = 15"
    # mycursor.execute(sql)
    # print(mycursor.rowcount, "record(s) affected")

    # sql = "INSERT INTO customers (name, address) VALUES (%s, %s)"
    # val = ("Ankit","Hall Bazar")
    # mycursor.execute(sql, val)
    # print(mycursor.rowcount, "record added")
    
    # sql = "UPDATE customers SET id = 14 WHERE name = 'Nikhil' "
    # mycursor.execute(sql)
    # print(mycursor.rowcount, "record(s) affected")
 
    # mycursor.execute("SHOW DATABASES")
    # for x in mycursor:
    #    print(x)
    
    print("\n----- Customers Table -----")
    mycursor.execute("SELECT * FROM customers")
    myresult = mycursor.fetchall()
    for x in myresult:
        print(x)
    
    print("\n----- Workers Table -----")
    mycursor.execute("SELECT * FROM workers")
    myresult = mycursor.fetchall()
    for x in myresult:
        print(x)
        
    # mycursor.execute("ALTER TABLE customers ADD COLUMN favsport VARCHAR(255)")
    # mycursor.execute("UPDATE customers AS c JOIN workers AS w ON c.id = w.id SET c.favsport = w.favsport")
    # print("Favsport added in Customers Table.....")
    
    # print("\nJoining Customers and Workers Table.....")
    # print("\n----- After Joining -----")
    # sql = "SELECT \
    #        customers.name AS customer, \
    #        workers.name AS worker \
    #        FROM customers \
    #        INNER JOIN workers"
    # mycursor.execute(sql)
    # myresult = mycursor.fetchall()
    # for x in myresult:
    #     print(x)
    
    # mycursor.execute("DROP TABLE IF EXISTS workers")
    # print("Table workers is deleted.....")
    
    connection.commit()
        
except Error as e:
    print(f"Error: {e}")

finally:
    if connection and connection.is_connected():
        connection.close()
        print("Connection closed")
