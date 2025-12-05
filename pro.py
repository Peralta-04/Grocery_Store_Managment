import sqlite3

# Create a connection for the "stocks" table
db_stocks = sqlite3.connect("Grocery_Project.db")
cn_stocks = db_stocks.cursor()

# Create a connection for the "stocks2" table
db_stocks2 = sqlite3.connect("Grocery_Project.db")
cn_stocks2 = db_stocks2.cursor()

# Functions for "stocks" table
def create_table_stocks():
    cn_stocks.execute('''CREATE TABLE IF NOT EXISTS stocks
                         (S_no INTEGER PRIMARY KEY, 
                          Product_ID INTEGER, 
                          product_name TEXT, 
                          quantity INTEGER, 
                          price REAL, 
                          category TEXT)''')
    db_stocks.commit()

def insert_rec_stocks():
    try:
        while True:
            sn = int(input("Enter Serial Number : "))
            pid = int(input("Enter Product ID of the item : "))
            pname = input("Enter name of the Product : ")
            prices = int(input("Enter Quantity of the Product : "))
            quanta = float(input("Enter Price of the Product : "))
            category = input("Enter Category of the item : ")
            cn_stocks.execute("INSERT INTO stocks VALUES(?, ?, ?, ?, ?, ?)", (sn, pid, pname, prices, quanta, category))
            db_stocks.commit()
            ch = input("Want more records? Press (N/n) to stop entry : ")
            if ch in "Nn":
                break
    except Exception as e:
        print("Error", e)

def update_rec_stocks():
    try:
        print("1. Serial Number")
        print("2. Product Name")
        print("3. Quantity")
        print("4. Price")
        print("5. Category")
        ch = int(input("Enter the choice : "))
        pid = int(input("Enter the Product_ID of the record you want to change : "))
        if ch == 1:
            sn = int(input("Enter Serial Number to Update : "))
            cn_stocks.execute("UPDATE stocks SET S_no = ? WHERE Product_ID = ?", (sn, pid))
        elif ch == 2:
            pname = input("Enter name of the Product to Update : ")
            cn_stocks.execute("UPDATE stocks SET product_name = ? WHERE Product_ID = ?", (pname, pid))
        elif ch == 3:
            prices = int(input("Enter new Quantity of the Product : "))
            cn_stocks.execute("UPDATE stocks SET quantity = ? WHERE Product_ID = ?", (prices, pid))
        elif ch == 4:
             quanta = float(input("Enter new Price of the Product: "))
             cn_stocks.execute("UPDATE stocks SET price = ? WHERE Product_ID = ?", (quanta, pid))
        elif ch == 5:
            category = input("Enter Category of the item to Update: ")
            cn_stocks.execute("UPDATE stocks SET category = ? WHERE Product_ID = ?", (category, pid))
        else:
            print("Wrong option selected.")
            return

        db_stocks.commit()
    except Exception as e:
        print("Error", e)

def delete_rec_stocks():
    try:
        pid = int(input("Enter Product ID to delete : "))
        cn_stocks.execute("DELETE FROM stocks WHERE Product_ID = ?", (pid,))
        db_stocks.commit()
    except Exception as e:
        print("Error", e)

def view_rec_stocks():
    try:
        pid = int(input("Enter the Product ID of the item you want to view : "))
        cn_stocks.execute("SELECT * FROM stocks WHERE Product_ID = ?", (pid,))
        myresult = cn_stocks.fetchone()
        if myresult:
            print(myresult)
        else:
            print("No record found for Product ID:", pid)
    except Exception as e:
        print("Error", e)

def view_all_stocks():
    try:
        cn_stocks.execute("SELECT * FROM stocks")
        myresult = cn_stocks.fetchall()
        for row in myresult:
            print(row)
    except Exception as e:
        print("Error", e)

# Functions for "stocks2" table
def create_table_stocks2():
    cn_stocks2.execute('''CREATE TABLE IF NOT EXISTS stocks2
                          (S_no INTEGER PRIMARY KEY, 
                           Product_ID INTEGER, 
                           Product_Name TEXT, 
                           Quantity INTEGER, 
                           Price REAL)''')
    db_stocks2.commit()

def insert_rec_stocks2():
    try:
        while True:
            sn = int(input("Enter Serial Number : "))
            pid = int(input("Enter Product ID of the item : "))
            pname = input("Enter name of the Product : ")
            prices = int(input("Enter Quantity of the Product : "))
            quanta = float(input("Enter Price of the Product : "))
            cn_stocks2.execute("INSERT INTO stocks2 VALUES(?, ?, ?, ?, ?)", (sn, pid, pname, prices, quanta))
            db_stocks2.commit()
            ch = input("Want more records? Press (N/n) to stop entry : ")
            if ch in "Nn":
                break
    except Exception as e:
        print("Error", e)

def update_rec_stocks2():
    try:
        print("1. Serial Number")
        print("2. Product Name")
        print("3. Quantity")
        print("4. Price")
        ch = int(input("Enter the choice : "))
        pid = int(input("Enter the Product_ID of the record you want to change : "))
        if ch == 1:
            sn = int(input("Enter Serial Number to Update : "))
            cn_stocks2.execute("UPDATE stocks2 SET S_no = ? WHERE Product_ID = ?", (sn, pid))
        elif ch == 2:
            pname = input("Enter name of the Product to Update : ")
            cn_stocks2.execute("UPDATE stocks2 SET Product_Name = ? WHERE Product_ID = ?", (pname, pid))
        elif ch == 3:
            prices = int(input("Enter new Quantity of the Product : "))
            cn_stocks2.execute("UPDATE stocks2 SET Quantity = ? WHERE Product_ID = ?", (prices, pid))
        elif ch == 4:
             quanta = float(input("Enter new Price of the Product: "))
             cn_stocks2.execute("UPDATE stocks2 SET Price = ? WHERE Product_ID = ?", (quanta, pid))
        else:
            print("Wrong option selected.")
            return

        db_stocks2.commit()
    except Exception as e:
        print("Error", e)

def delete_rec_stocks2():
    try:
        pid = int(input("Enter Product ID to delete : "))
        cn_stocks2.execute("DELETE FROM stocks2 WHERE Product_ID = ?", (pid,))
        db_stocks2.commit()
    except Exception as e:
        print("Error", e)

def view_rec_stocks2():
    try:
        pid = int(input("Enter the Product ID of the item you want to view : "))
        cn_stocks2.execute("SELECT * FROM stocks2 WHERE Product_ID = ?", (pid,))
        myresult = cn_stocks2.fetchone()
        if myresult:
            print(myresult)
        else:
            print("No record found for Product ID:", pid)
    except Exception as e:
        print("Error", e)

def view_all_stocks2():
    try:
        cn_stocks2.execute("SELECT * FROM stocks2")
        myresult = cn_stocks2.fetchall()
        for row in myresult:
            print(row)
    except Exception as e:
        print("Error", e)

# Create tables if they don't exist
create_table_stocks()
create_table_stocks2()

while True:
    print("MENU")
    print("1. Insert Record (stocks)")
    print("2. Update Record (stocks)")
    print("3. Delete Record (stocks)")
    print("4. Display Record (stocks)")
    print("5. Insert Record (stocks2)")
    print("6. Update Record (stocks2)")
    print("7. Delete Record (stocks2)")
    print("8. Display Record (stocks2)")
    print("9. View All Records (stocks)")
    print("10. View All Records (stocks2)")
    print("11. Exit")
    cho = int(input("Enter your choice <1-11> = "))
    if cho == 1:
        insert_rec_stocks()
    elif cho == 2:
        update_rec_stocks()
    elif cho == 3:
        delete_rec_stocks()
    elif cho == 4:
        view_rec_stocks()
    elif cho == 5:
        insert_rec_stocks2()
    elif cho == 6:
        update_rec_stocks2()
    elif cho == 7:
        delete_rec_stocks2()
    elif cho == 8:
        view_rec_stocks2()
    elif cho == 9:
        view_all_stocks()
    elif cho == 10:
        view_all_stocks2()
    elif cho == 11:
        db_stocks.close()
        db_stocks2.close()
        break
    else:
        print("Wrong option selected.")

