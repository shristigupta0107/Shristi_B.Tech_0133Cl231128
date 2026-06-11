class AccountLockedError(Exception):
    pass
class LoginSystem:
    def __init__(self):
        self.__password = "python@123"
        self.__attempts = 3
        
    def login(self,password):
        if password == self.__password:
            print("login successfull")
        else:
            self.__attempts -= 1
            print("Wrong password!")
            print("Remaining attempts:",self.__attempts)
        if self.__attempts == 0:
            raise
        
        AccountLockedError("Account Locked!")
a = LoginSystem()
try:
    a.login("abc")
    a.login("123")
    
    
except AccountLockedError as e:
    print(e)
finally:
    print("login successfully")