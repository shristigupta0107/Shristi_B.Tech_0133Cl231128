class UnderAgeError(Exception):
    pass
class InvalidAgeError(Exception):
    pass

class AgeVerification:
    def set_Age(self,age):
        if age < 0 :
            raise ValueError("Age cannot be negative")
        elif age < 18:
            raise UnderAgeError("Under Age")
        elif age < 100:
            raise InvalidAgeError(" Invalid Age")
        
        else:
            print("Age Accepted")
            
a = AgeVerification()
try:
    age = int(input("Age"))
    a.set_Age(age)
except ValueError as e:
    print(e)
    
except UnderAgeError as e:
    print(e)
    
except InvalidAgeError as e:
    print(e)
    
finally:
    print("Age Verification")
