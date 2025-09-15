import os
FILE='KRISH.txt'

def add_epployee():
    
    with open(FILE,'a') as f:
        name=input("enter your name")
        id=int(input("enter your id"))
        department=input("enetr your department")
        salary=int(input("enter your salary"))
        f.writelines(f"{name},{id},{department},{salary}\n")
        
def view_employee():
    if not os.path.exists(FILE):
        print("⚠️ File not exists")
        return
    with open (FILE,'r') as f:
        for i in f:
            name,id,dep,salary=i.strip().split(",")
            print(f"Name {name},Id {id},Dep {dep},Salary {salary}")
            
def search_employee():
    if not os.path.exists(FILE):
        print("⚠️ File not exists")
        return
    found=False
    usr_id=input("enter your id")
    with open(FILE,'r') as f:
        for i in f:
            name,id,dep,salary=i.strip().split(",")
            
            if id==usr_id:
                print(f"Name {name},Id {id},Dep {dep},Salary {salary}")
                found=True
    if not found:
        print("❌Studen record not foun")
        print()            
def Edit_employee():
    if not os.path.exists(FILE):
        print("⚠️ File not exists")
        return
    edit=False
    
    usr_input=input("enter the id:")
    new_line=[]
    with open(FILE,'r') as f:
          for i in f:
            name,id,dep,salary=i.strip().split(",")
            if usr_input==id:
                name=input("enter your name")
                id=int(input("enter your id"))
                department=input("enetr your department")
                salary=int(input("enter your salary"))
                new_line.append(f"{name},{id},{dep},{salary}\n")
                edit=True
            else:
                new_line.append(i)
    if edit:
        print("✅ Employee record edit successfully")
    if not edit:
        print("❌Error")                
    with open(FILE,'w')as f:
        f.writelines(new_line)               
def delete():
    if not os.path.exists(FILE):
        print("⚠️ File not exists")
        return
    delete=False
    
    usr_input=input("enter your id")
    new_line=[]
    with open(FILE,'r') as f:
          for i in f:
            name,id,dep,salary=i.strip().split(",")
            if usr_input==id:
                continue
            new_line.append(i)
            delete=True
    with open(FILE, 'w') as f:
        f.writelines(new_line)
    if delete:
        print("✅ Deleted successfully")
    if not delete:
        print("❌Error")       
                   
            
while True:
    print("====Employee management system===")
    print("1.Add employees")
    print("2.View employees")
    print("3.Search")
    print("4.Edit employee")
    print("5.Delete employee")
    print("6.Exits")
    
    
    usr_input=input("enter your choice")
    
    if usr_input=="1":
        add_epployee()
    elif usr_input=="2":
        view_employee()
    elif usr_input=="3":
        search_employee()
    elif usr_input=="4": 
         Edit_employee()
    elif usr_input=="5":
        delete()
             
    elif usr_input==6:
        print("Bye")
        break
    else:
        print("⚠️ Invalid choice")
     

       
            
            
            
        
       
            
            
                    




