from console import console, Texts
from Admin import Admin

class StockManagement:
    def __init__(self):
        pass
    
    def start(self):
        print("-------------------------------------------")
        print("| WELCOME TO YOUR STOCK MANAGEMENT SYSTEM |")
        print("-------------------------------------------")
        
        while (True):
        
            print("\nPlease select an option: \n")
            print("1. Admin")
            #print("2. User")
            print("3. Exit")
            
            option = input("Enter an option: ")
            
            try:
                if int(option) == 1:
                    Admin.admin()
                
                elif int(option) == 2:
                    pass
                
                elif int(option) == 3:
                    exit(1)
                
                else:
                    raise ValueError
            except ValueError:
                console.print(Texts.error("Please, enter a valid option"))
            


if __name__ == "__main__":
    stock = StockManagement()
    stock.start()