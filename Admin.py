from rich.table import Table
from common import Person
from console import console, Texts
from validations import Validator
from exceptions import ValidationError

class Admin:
    
    logged_in_user = None
    
    admin_users = [
        Person(1, "Christian MPANO", "chris", "123Chris"),
    ]
    
    
    @classmethod
    def login(cls, username, password):
        
        for admin_user in cls.admin_users:
            if admin_user.username == username:
                if admin_user.password == password:
                    cls.logged_in_user = admin_user
                    return True    
                
                console.print(Texts.error("Invalid Password! "))
                return False
            
            console.print(Texts.error("Invalid Username! "))
            return False
    
    
    @classmethod
    def add_user(cls):
                
        while True:
            try:
                
                name = input("Enter name: ")
                
                username = input("Enter username: ")
                                    
                password = input("Enter password: ")
                
                Validator.validate_name(name)
                
                Validator.validate_username(username, cls.admin_users)
                
                Validator.validate_password(password)
                
                new_user = Person(len(cls.admin_users) + 1, name, username, password)
                
                cls.admin_users.append(new_user)
                
                console.print(Texts.success("User added successfully"))
                
                return True
            except ValidationError as e:
                console.print(Texts.error(e))
    
    @classmethod
    def admin(cls):
        print("|          Admin Panel:          |")
        print("----------------------------------")
        
        while True:
        
            print("Select an option: \n")
            print("1. Login")
            
            print("2. Exit")
            
            option = input("Enter option: ")
            
            try:
                if int(option) == 1:
                    username = input("Enter your username: ")
                    password = input("Enter your password: ")
                    response = cls.login(username, password)
                    if response == True:
                        cls.activity()
                        
                elif int(option) == 2:
                    break
                
                else:
                    raise ValueError
            
            except ValueError:
                console.print(Texts.error("Please Enter a valid option\n"))
            
           
    @classmethod
    def view_all_users(cls):
        users_table = Table(title="Users List")
        users_table.add_column("[blue bold]ID[/blue bold]")
        users_table.add_column("[blue bold]Name[/blue bold]")
        users_table.add_column("[blue bold]Username[/blue bold]")
        
        for user in cls.admin_users:
            users_table.add_row(str(user.u_id), user.name, user.username)
        
        console.print(users_table)
        
    @classmethod
    def delete_user(cls, user_id):
        user = None
        for admin_user in cls.admin_users:
            print(f"current user id {admin_user.u_id} {user_id}")
            print(type(admin_user.u_id))
            print(type(user_id))
            if admin_user.u_id == user_id:
                cls.admin_users.remove(admin_user)
                console.print(Texts.success("User deleted successfully!"))
                return
        console.print(Texts.error(f"User not found with id {user_id}"))
        
    @classmethod
    def update_user(cls, user_id):
        for admin_user in cls.admin_users:
            if admin_user.u_id == user_id:
                name = input(f"Enter new name or leave it empty to prevent update ({admin_user.name}): ")
                if name == "":
                    name = admin_user.name
                    
                username = input(f"Enter new username or leave it empty to prevent update ({admin_user.username}): ")
                
                if username == "":
                    username = admin_user.username
                    
                password = input("Enter new password or leave it empty to prevent update: ")
                
                if password == "":
                    password = admin_user.password
                
                # since objects are mutable
                admin_user.name = name
                admin_user.username = username
                admin_user.password = password
                
                console.print(Texts.success("User updated successfully\n"))
                return
        
        console.print(Texts.error(f"User not found with id {user_id}"))
        
                
    @classmethod
    def view_user(cls, user_id):
        for user in cls.admin_users:
            if user.u_id == user_id:
                user_table = Table(title="Specific user")
                user_table.add_column("ID")
                user_table.add_column("Names")
                user_table.add_column("Username")
                
                user_table.add_row(str(user.u_id), user.name, user.username)
                console.print(user_table)
                return
                
        console.print(Texts.error("User not found!"))
                
    
    @classmethod
    def activity(cls):
        while True:
            
            print("Select an option: \n")
            print("1. Add new user: ")
            print("2. View All users: ")
            print("3. Delete a user:")
            print("4. Update user: ")
            print("5. View specific user: ")
            print("6. Exit: ")
            
            option = input("Enter an option: ")
            
            try:
                if int(option) == 1:
                    cls.add_user()
                    
                elif int(option) == 2:
                    cls.view_all_users()
                    
                elif int(option) == 3:
                    while True:
                        user_id = input("\nEnter the user id to delete the user: ")
                        try:
                            if int(user_id):
                                cls.delete_user(int(user_id))
                                break
                        except ValueError:
                            console.print(Texts.error("\nInvalid user id\n"))
                            break
                            
                elif int(option) == 4:
                    while True:
                        user_id = input("\nEnter the user id to update the user: ")
                        try:
                            if int(user_id):
                                cls.update_user(int(user_id))
                                break
                        except ValueError:
                            console.print(Texts.error("\nInvalid user id\n"))
                            break
                        
                elif int(option) == 5:
                    user_id = input("\nEnter the user id to view the user: ")
                    try:
                        if int(user_id):
                            cls.view_user(int(user_id))
                            break
                    except ValueError:
                        console.print(Texts.error("\nInvalid user id\n"))
                        
                    
                elif int(option) == 6:
                    break
                else:
                    raise ValueError
                    
            except ValueError:
                console.print(Texts.error("Invalid option selected."))