import mysql.connector as ms

db = ms.connect(host="localhost", user="root", passwd="hello123", database="Grocery_Project")
cn = db.cursor()

def insert_rec():
    try:
        while True:
            sn = int(input("Enter Serial Number : "))
            pid = int(input("Enter Product ID of the item : "))
            pname = input("Enter name of the Product : ")
            prices = int(input("Enter Quantity of the Product : "))
            quanta = float(input("Enter Price of the Product : "))
            category = input("Enter Category of the item : ")
            cn.execute("INSERT INTO stocks VALUES({}, {}, '{}', {}, {}, '{}')".format(sn, pid, pname, quanta, prices, category))
            db.commit()
            ch = input("Want more records? Press (N/n) to stop entry : ")
            if ch in "Nn":
                break
    except Exception as e:
        print("Error", e)

def update_rec():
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
            cn.execute("UPDATE stocks SET S_no = {} WHERE {pid}".format(sn, pid))
        elif ch == 2:
            pname = input("Enter name of the Product to Update : ")
            cn.execute("UPDATE stocks SET product_name = '{}' Product_ID = {}".format(pname, pid))
        elif ch == 3 :
            prices = int(input("Enter new Quantity of the Product : "))
            cn.execute("UPDATE stocks SET quantity = {} WHERE Product_ID = {}".format(prices, pid))
        elif ch == 4 :
             quanta = float(input("Enter new Price of the Product: "))
             cn.execute("UPDATE stocks SET price = {} WHERE Product_ID = {}".format(quanta, pid))
        elif ch == 5 :
            category = input("Enter Category of the item to Update: ")
            cn.execute("UPDATE stocks SET category = '{}' WHERE Product_ID = {}".format(category, pid))
        else:
            print("Wrong option selected.")
            return
        
        db.commit()
    except Exception as e:
        print("Error", e)

def delete_rec():
    try:
        pid = int(input("Enter Product ID to delete : "))
        cn.execute("DELETE FROM stocks WHERE Product_ID = {}".format(pid))
        db.commit()
    except Exception as e:
        print("Error", e)

def view_rec() :
    try :
        pid = int(input("Enter the Product ID of the item you want to view : "))
        cn.execute("SELECT * FROM stocks WHERE Product_ID = {}".format(pid))
        myresult = cn.fetchone()
        if myresult :
            print(myresult)
        else :
            print("No record found for Product ID:", pid)
    except Exception as e :
            print("Error", e)

def view_stocks() :
    try :
        cn.execute("SELECT * FROM Stocks")
        myresult = cn.fetchall()
        print(myresult)
    except Exception as e :
        print("Error", e)

def view_stocks2() :
    try :
        cn.execute("SELECT * FROM Stocks2")
        myresult = cn.fetchall()
        print(myresult)
    except Exception as e :
        print("Error", e)

def view_individual_record_from_stocks2() :
    try :
        pid = int(input("Enter Product ID to view the record : "))
        cn.execute("SELECT * FROM Stocks2 WHERE Product_ID = {}".format(pid))
        myresult = cn.fetchall()
        if myresult:
            print(myresult)
        else :
            print("No record found for Product ID :", pid)
    except Exception as e:
        print("Error", e)

while True :
    print("MENU\n1. Insert Record\n2. Update Record\n3. Delete Record\n4. Display Record\n5. Display Stocks\n6. Display Stocks2\n7. Exit")
    cho = int(input("Enter your choice <1-7> = "))
    if cho == 1 :
        insert_rec()
    elif cho == 2 :
        update_rec()
    elif cho == 3 :
        delete_rec()
    elif cho == 4 :
        view_rec()
    elif cho == 5 :
        view_stocks() 
    elif cho == 6 :
        view_stocks2()
    elif cho == 7 :
        break
    else :
        print("Wrong option selected.")

db.close()
