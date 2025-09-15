import json
import os

FILE="krish.json"

def load_json():
    if not os.path.exists(FILE):
        return []
    with open(FILE,'r') as f:
        return json.load(f)
def save_data(data):
    with open(FILE,'w') as f:
        json.dump(data,f,indent=4) 
        
def add_employee():
    employees=load_json()
    name=input("eneter your name ")
    id=int(input("enter your id "))
    salary=int(input("eneter your salary "))
    dep=input("enter your department ")
    
    for emp in employees:
        if emp['id'] == id:
            print("❌ id already exists")
            return
            
    employee={
        'name':name,
        'id':id,
        'salary':salary,
        'dep':dep
    }
    employees.append(employee) 
    save_data(employees)
    print("✅ Employee details add successfully")
    
def view():
    employees=load_json()
    if not employees:
        print("⚠️record not found")
        return
    
    for emp in employees:
     
       print(f"Name {emp['name']} Id {emp['id']},Salary {emp['salary']} ,department {emp['dep']}")
       
def search():
    employees=load_json()
    search=False
    usr_input=int(input("eneter your id"))
    
    for emp in employees:
        if emp["id"] == usr_input:
            print(f"Name {emp['name']} Id {emp['id']},Salary {emp['salary']} ,departmen t{emp['dep']}")
            search=True
    if search:
        print("🌟 Employee Found successfully")
    if not search:
        print("⚠️ Employee not found") 
def edit_record():
    employees=load_json()
    found=False
    urs_input=int(input("enter id"))
    
    for emp in  employees:
        if emp['id'] == urs_input:
            emp['name']=input("enter your name: ")
            emp['id']=int(input("enter your id: "))
            emp['salary']=int(input("enter your salary: "))
            emp['dep']=input("enter your department: ")
            found=True
            break
    if found:
        save_data(employees)
def delete():
    employees=load_json()
    delete=False
    urs_input=int(input("enter id "))
    for emp in employees:
        if emp['id'] == urs_input:
            employees.remove(emp)
            delete=True
    if delete:
        save_data(employees)
        print("✅ Employee deleted successfully.")
    else:
        print("⚠️ Employee not found") 
            
                               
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
       add_employee()
    elif usr_input=="2":
         view()
    elif usr_input=="3":
       search()
    elif usr_input=="4": 
         edit_record()
    elif usr_input=="5":
        delete()
             
    elif usr_input=="6":
        print("Bye")
        break
    else:
        print("⚠️ Invalid choice")

            
        
   
        
    
    
