#SQL connectivity program for Band Management

import mysql.connector as m
import prettytable as p

try:
    while True:
        con = m.connect(host = "localhost", user = "root", passwd = "student")
        cur = con.cursor()

        q = "create database if not exists Band"
        cur.execute(q)
        con.commit()

        q = "use band"
        cur.execute(q)

        q = """create table if not exists Instruments (Instrument_Code int primary key,
        Instrument_Name varchar(40) not null, Instrument_Type varchar(20) not null, No_Instruments int)"""
        cur.execute(q)

        q = """create table if not exists Cadets (Roll_No int primary key, Name varchar(30) not null, Class int not null, Sec char(1) not null, 
        House varchar(30) not null, Instrument_Code int, constraint myfkey foreign key(Instrument_Code) references
         Instruments(Instrument_Code))"""
        cur.execute(q)

        try:
            q = "insert into Instruments values (1, 'Mace', 'Mace', 7)"
            cur.execute(q)
            con.commit()
        except:
            pass

        try:
            q = "insert into Instruments values (2, 'Euphonium', 'Brass', 7)"
            cur.execute(q)
            con.commit()
        except:
            pass

        try:
            q = "insert into Instruments values (3, 'Trumpet', 'Brass', 13)"
            cur.execute(q)
            con.commit()
        except:
            pass

        try:
            q = "insert into Instruments values (4, 'Tuba/Bass', 'Brass', 3)"
            cur.execute(q)
            con.commit()
        except:
            pass

        try:
            q = "insert into Instruments values (5, 'French Horn', 'Brass', 3)"
            cur.execute(q)
            con.commit()
        except:
            pass

        try:
            q = "insert into Instruments values (6, 'Cornet', 'Brass', 1)"
            cur.execute(q)
            con.commit()
        except:
            pass

        try:
            q = "insert into Instruments values (7, 'Trombone', 'Brass', 2)"
            cur.execute(q)
            con.commit()
        except:
            pass

        try:
            q = "insert into Instruments values (8, 'Bugle', 'Brass', 18)"
            cur.execute(q)
            con.commit()
        except:
            pass

        try:
            q = "insert into Instruments values (9, 'Saxophone', 'Brass', 2)"
            cur.execute(q)
            con.commit()
        except:
            pass

        try:
            q = "insert into Instruments values (10, 'Alto-Saxophone', 'Silver', 1)"
            cur.execute(q)
            con.commit()
        except:
            pass

        try:
            q = "insert into Instruments values (11, 'Kettle/Side Drum', 'Percussion', 12)"
            cur.execute(q)
            con.commit()
        except:
            pass

        try:
            q = "insert into Instruments values (12, 'Bass Drum', 'Percussion', 4)"
            cur.execute(q)
            con.commit()
        except:
            pass

        try:
            q = "insert into Instruments values (13, 'Cymbals', 'Percussion', 3)"
            cur.execute(q)
            con.commit()
        except:
            pass

        try:
            q = "insert into Instruments values (14, 'Guitar', 'String', 2)"
            cur.execute(q)
            con.commit()
        except:
            pass

        s = [" "*35+"Menu".upper()+" "*35]
        n = p.PrettyTable(s)
        mnu = ["1. Add Cadet to Band", "2. Display List of Band Cadets", "3. Search for Roll No.",
               "4. Remove Cadet from Band", "5. Add Instrument to Band", "6. Display List of Instruments", "0. Exit"]
        for rw in mnu:
            n.add_row([rw])

        def check_cadet(rno):
            q = f"select Roll_No from cadets"
            cur.execute(q)
            rnos = cur.fetchall()
            rollnos = list()
            for roll in rnos:
                roll = list(roll)
                rollnos.extend(roll)
            for roll in rollnos:
                if roll == rno:
                    return True
            else:
                return False
        def add_cadet(rno, name, clss, house, inst_name):
            q = "select * from instruments"
            cur.execute(q)
            loi = cur.fetchall()
            for i in loi:
                if i[1].lower() == inst_name.lower():
                    inst_code = i[0]
                    q = f"insert into Cadets values ({rno}, '{name}', {clss}, '{sec}', '{house}', {inst_code})"
                    cur.execute(q)
                    con.commit()
                    print("Cadet added successfully...")
                    break
            else:
                print("Instrument not Available!!!")

        def disp_cadets():
            q = "select Roll_No, Name, Class, House, Instrument_Name, Instrument_Type from Cadets natural join Instruments"
            cur.execute(q)
            columns = ["Roll No", "Name", "Class", "House", "Instrument Played by Cadet", "Instrument Type"]
            lc = p.PrettyTable(columns)
            lobc = cur.fetchall()
            for row in lobc:
                lrow = list(row)
                for item in lrow:
                    try:
                        item.title()
                    except:
                        pass
                lc.add_row(lrow)
            print(lc)

        def search_cadet(rno):
            q = f"select Roll_No, Name, Class, House, Instrument_Name, Instrument_Type from Cadets natural join Instruments where Roll_No = {rno}"
            cur.execute(q)
            lobc = cur.fetchall()
            column = ["Roll No", "Name", "Class", "House", "Instrument Played by Cadet", "Instrument Type"]
            cdt = p.PrettyTable(column)
            cdt.add_rows(lobc)
            if check_cadet(rno):
                print(cdt)
            else:
                print("No cadet with the Roll No was found...")

        def del_cadet(rno):
            q = f"delete from Cadets where Roll_No = {rno}"
            cur.execute(q)
            con.commit()
            print("Cadet removed successfully...")

        def check_inst(inst_name):
            q = "select * from Instruments"
            cur.execute(q)
            loi = cur.fetchall()
            for i in loi:
                if i[1].lower() == inst_name.lower():
                    return True
            else:
                return False

        def add_inst(inst_name, inst_type, no_inst):
            if check_inst(inst_name):
                print("Instrument already exists!!!")
            else:
                q1 = "select * from Instruments"
                cur.execute(q1)
                loi = cur.fetchall()
                new_inst_code = loi[-1][0] + 1
                q2 = f"insert into Instruments values({new_inst_code}, '{inst_name}', '{inst_type}', {no_inst})"
                cur.execute(q2)
                con.commit()
                print("Instrument added successfully...")

        def display_inst():
            q = "select * from Instruments"
            cur.execute(q)
            c = ["Instrument Code", "Instrument Name", "Instrument Type", "No. of Instruments"]
            d = p.PrettyTable(c)
            x = cur.fetchall()
            for inst in x:
                d.add_row(inst)
            print(d)

        ch = 10
        while ch != 0:
            print(n)
            try:
                ch = int(input("Enter your choice:\t"))
            except ValueError:
                print("Enter a valid choice!!!")
                continue
            if ch == 1:
                    while True:
                        try:
                            rno = int(input("Enter Roll No of Cadet:\t"))
                            break
                        except ValueError:
                            print("Enter valid Roll No.!!!")
                            continue
                    if not check_cadet(rno):
                        name = input("Enter Name of Cadet:\t")
                        while True:
                            try:
                                clss = int(input("Enter Class of Cadet(in numbers):\t"))
                                break
                            except ValueError:
                                print("Enter valid class!!!")
                                continue
                        while True:
                                sec = input("Enter Section of the Cadet:\t")
                                if len(sec) == 1:
                                    break
                                else:
                                    print("Enter valid Section!!!")
                        house = input("Enter House of the Cadet:\t")
                        house = house.capitalize()
                        inst_name = input("Enter name of Instrument played by Cadet:\t")
                        inst_name = inst_name.capitalize()
                        add_cadet(rno, name, clss, house, inst_name)
                    else:
                        print("Roll No already added...")
            elif ch == 2:
                disp_cadets()
            elif ch == 3:
                    while True:
                        try:
                            rno = int(input("Enter cadet Roll No to search:\t"))
                            search_cadet(rno)
                            break
                        except ValueError:
                            print("Enter a valid Roll No!!!")
                            continue
            elif ch == 4:
                while True:
                    try:
                        rno = int(input("Enter Roll No of Cadet to remove from Band:\t"))
                    except ValueError:
                        print("Enter a valid Roll No!!!")
                        continue
                    try:
                        del_cadet(rno)
                        break
                    except:
                        print("Roll No not found!!!")
            elif ch == 5:
                inst_name = input("Enter name of the Instrument:\t")
                if check_inst(inst_name) == True:
                    print("Instrument already added!!!")
                else:
                    inst_type = input(f"Enter type of the Instrument {inst_name}:\t")
                    while True:
                        try:
                            no_inst = int(input(f"Enter no. of {inst_name+'s'} available:\t"))
                            add_inst(inst_name, inst_type, no_inst)
                            break
                        except ValueError:
                            print("Enter no. of instruments again!!!")
            elif ch == 6:
                display_inst()
            elif ch == 0:
                exit()
            else:
                print("Enter a valid choice!!!")
except ConnectionRefusedError:
    print("Error! Could not connect with SQL:( :( :(")
