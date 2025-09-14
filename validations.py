from common import Person
from exceptions import ValidationError

class Validator:
    
    @staticmethod
    def validate_password(password: str) -> bool:
        if (len(password) < 8):
            raise ValidationError("Password less than required length")
        
        return True
    
    @staticmethod
    def validate_username(username: str, users: list[Person]) -> bool:
        for user in users:
            if user.username == username:
                raise ValidationError("Username already taken")
            
        return True
    
    @staticmethod
    def validate_name(name: str) -> bool:
        if (len(name) < 3):
            raise ValidationError("Name should be atleast 3 characters")
        
        return True