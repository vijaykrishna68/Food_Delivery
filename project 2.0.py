import mysql.connector as sql
conct=sql.connect(host='localhost',user='root',password= 'vijay_682004')
if conct.is_connected():
         print('success')
cur= conct.cursor()
cur.execute("create database if not exists fooddelivery")
cur.execute("use fooddelivery")
important= '''create table if not exists restraunt
(resno int not null primary key,
resname char(50),
placename char(50),
rating decimal,
rescusine char(25),
rescont char(50));

'''
cur.execute(important)
def about():
     print("\n About project")
     ans= input("\n do you wanna know about the project?"                  "\n type 'yes' if you want to continue")
     if ans== 'yes':
          print('*************************************<ABOUT THE PROJECT>**************************************:')
          print('\nThis project is being done for our class 12 board submission. \n This program mainly focuses on all the teachings of this year , which includes python,mysql and networking. \n\n The project we are making is based of a food delivery service. The motive of this program is to display and \n edit restraunts names, their contact info and more! \n It also stimulates the experience of ordering food.\n \n This program has  two different login modes , which are the admin mode and the customer mode. \n\n\n *ADMIN MODE* \n\n While entering the admin mode , one gets all the admin previliges from the back end of the program.which here, gives them the access to edit and add restraunt details and also their menus.\n\n\n *CUSTOMER MODE* \n\n in the customer mode , the logged in client acts as a customer to the provided service, here, ehisch is getting food delivered to their place . The customer first gets to choose the restraunt he wants and then is taken to the \n menu card page of the selected hotel, which is followed by the final steps of providing the program their address. ')
             
#functions for admin:

italy={'lasagna':150,'sphagetti':120,'pizza':300}
chinese={'Noodles':120,'Snake tandoori':300,'dumplings':150}
Indian={'Biriyani':150,'Dosa':50,'Chappati':70}
American={'Burger':170,'Sandwich':70,'garlic bread toast':120}
Drinks={'Coffee':50,'Cold coffee':70,'Mojito':65}
    
def addres():

         print('\n Adding restrtaunt')
         sno=int(input("Enter the  serial number of the restraunt"))
         name= input('Enter the name of the restraunt:')
         place= input('Enter the region of the restraunt:')
         rating= float(input('Enter the public rating of the restraunt'))
         contact= input('Enter the contact number and name of the manager')
         cusine=input('Enter the cuisine of the restraunt.')        
         resmenu=input('Enter the menu of the entered restraunt')
         a= "insert into restraunt values ({},'{}','{}',{},'{}','{}')".format(sno,name,place,rating,cusine,contact)
         cur.execute(a)
         conct.commit()
         
def editres():
        print("\n\n EDITING RESTRAUNT DETAILS")
        
        a=input(print("1.To edit the name of the restraunt, press a. \n 2. To edit the place the restraunt is located in, press b. \n 3.To edit the average rating of the restraunt, press c. \n 4. To edit the contact details of the resraunt, press d. \n 5. To edit the food menu of the restrtaunt, press e."))
        
        if a=='a':
                newname=input("enter the new name to be changed")
                mod1=int(input("enter the number of the restraunt to be modified"))  
                q="select * from restraunt"
                cur.execute(q)
                foodata= cur.fetchall()
                for i in foodata:
                    if i[0]==mod1:
                        z="update restraunt set resname='{}'".format(newname)
                        cur.execute(z)
                        conct.commit()
        elif a=='b':
            
            newplace= input("enter the name of the new place of the restraunt")
            mod1=int(input("enter the number of the restraunt to be modified"))  
            q="select * from restraunt"
            cur.execute(q)
            foodata= cur.fetchall()
            for i in foodata:
                 if i[0]==mod1:
                    z="update restraunt set placename='{}'".format(newplace)
                    cur.execute(z)
                    conct.commit()
        elif a=='c':
            newrating= float(input("enter the new rating"))
            mod1=int(input("enter the number of the restraunt to be modified"))  
            q="select * from restraunt"
            cur.execute(q)
            foodata= cur.fetchall()
            for i in foodata:
                 if i[0]==mod1:
                     z="update restraunt set rating={}".format(newrating)
                     cur.execute(z)
                     conct.commit()
        elif a=='d':
            newcont=input("enter the contact information to be changed")
            mod1=int(input("enter the number of the restraunt to be modified"))  
            q="select * from restraunt"
            cur.execute(q)
            foodata= cur.fetchall()
            for i in foodata:
                 if i[0]==mod1:
                     z="update restraunt set rescont={}".format(newcont)
                     cur.execute(z)
                     conct.commit()
        elif a=='e':
            newmenu=input('enter the new menu to be changed')
            mod1=int(input("enter the number of the restraunt to be modified"))  
            q="select * from restraunt"
            cur.execute(q)
            foodata= cur.fetchall()
            for i in foodata:
                 if i[0]==mod1:
                     z="update restraunt set resmenu='{}'".format(newmenu)
                     cur.execute(z)
                     conct.commit()  
                      
            
            
def deleteres():
         print("******DELETING A RESTRAUNT*****")
         ndel=int(input("enter the number of the restraunt you want to delete"))
         z="select * from restraunt"
         cur.execute(z)
         foodata= cur.fetchall()
         for i in foodata:
                  if i[0]==ndel:
                     x="delete from restraunt where resno={}".format(ndel)
                     cur.execute(x)
                     conct.commit()
                     
    
    
def listofres():
    print("*******\n LIST OF THE RESTRAUNTS********")
    x="select * from restraunter"
    cur.execute(x)
    print("\n RESTRAUNT S.NO      \tRESTRAUNT NAME     \t PLACE OF THE RESTRAUNT     \t RATING OF THE RESTRAUNT     \t CUSINE     \t   CONTACT DETAILS")
    z= cur.fetchall()
    for i in z :
        print(i[0],'\t',i[1],'\t',i[2],'\t',i[3],'\t',i[4])
def admin():
         repadmin='y'
         while repadmin=='y' or repadmin=='y':
                  print("\n Admin module")
                  print("1.Add restraunt")
                  print("2.Edit reatraunt details")
                  print("3. Delete restraunt")
                  print("4.List of restraunts'")
                  print("5. BACK TO MAIN MENU")
                  ch=int(input("enter the option"))
                  if ch==1:
                           addres()
                  elif ch==2:
                           editres()
                  elif ch==3:
                           deleteres()
                  elif ch==4:
                           listofres()
                  repadmin=input('do you want to continue with? the same module')
                  menu()
#modules/functions for customer function:         

def customer():
         print("\n Customer")
         req='y'
         if req=='y':
             print("##### ENJOY EATING!!  ##### ")
             c=input(" Are You Hungry??!")
             if c=='yes':
                 askmenu()
             
         
def askmenu():
     
         x= "select * from restraunter"
         cur.execute(x)
         e=cur.fetchall()
         for i in e :
             print (i)
         b=int(input("enter the restraunt you want to order from."))
         if b==1:
             order()
         elif b==2:
             order()
         elif b==3:
             order()
         
    



def order():
    q=input("If you want to choose italian cuisine, press 'a'. \n If you want to choose chineese cuisine,press 'b'.\n If you want to choose Indian cuisine, press 'c'. \n If you want to choose American cuisine, press 'd'. \n If you want to choose Drinks, press'e'.") 
    if q=='a':
        print(italy)
        a=input("Enter the dish you want to order")
        b=input("Enter the second dish you want to order")
        c=italy.get(a)
        d=italy.get(b)
        print('your bill is',c+d)
        ask=input('do you want to order more?')
        if ask=='yes':
            order()
    elif q=='b':
        print(chinese)
        a=input("Enter the dish you want to order")
        b=input("Enter the second dish you want to order")
        c=chinese.get(a)
        d=chinese.get(b)
        print('your bill is',c+d)
        ask=input('do you want to order more?')
        if ask=='yes':
            order()
        
    elif q=='c':
        print(Indian)
        a=input("Enter the dish you want to order")
        b=input("Enter the second dish you want to order")
        c=Indian.get(a)
        d=Indian.get(b)
        print('your bill is',c+d)
        ask=input('do you want to order more?')
        if ask=='yes':
            order()
    elif q=='d':
        print(American)
        a=input("Enter the dish you want to order")
        b=input("Enter the second dish you want to order")
        c=American.get(a)
        d=American.get(b)
        print('your bill is',c+d)
        ask=input('do you want to order more?')
        if ask=='yes':
            order()
    elif q=='e':
        print(Drinks)
        a=input("Enter the dish you want to order")
        b=input("Enter the second dish you want to order")
        c=Drinks.get(a)
        d=Drinks.get(b)
        print('your bill is',c+d)
        
    

               
         
def menu():
         repeat='yes'
         while repeat=='yes' or repeat=='yes':
                  print("1.about project")
                  print("2.admin")
                  print("3.customer")
                  print("4.exit")
                  ch=int(input("\n enter your choice"))
                  if ch==1:
                           about()
                  elif ch==2:
                           admin()
                  elif ch==3:
                           customer()
                  elif ch==4:
                           break
                  else:
                           print("\n Invalid choice")
                           break
                  repeat=input("do you want to execute again?")
menu()

