# modules and variables
from abc import ABC,abstractmethod
import random
import string

# create password generator abstract class
class PasswordGeneratorAbstract(ABC):
    @abstractmethod #decorative to enforce to implement abstract method
    def generate_password(self,lenght = 8):
        pass

# create numeric password generator
class NumericPassworGenerator(PasswordGeneratorAbstract):
    letters = string.digits
    def generate_password(self, lenght = 8):
    #    return super().generate_password(lenght)   ?
        result = ""
        for _ in range(lenght):
            result += str(random.choice(self.letters))
        return result

# create letter password generator
class letterPasswordGenerator(PasswordGeneratorAbstract):
    letters = string.ascii_letters
    def generate_password(self, lenght = 8):
        #return super().generate_password(lenght)
        return "".join(str(random.choice(self.letters)) for _ in range(lenght))


# create mixed password generator
class MixedPasswordGenerator(PasswordGeneratorAbstract):
    letters = string.ascii_letters + string.digits
    def generate_password(self, lenght = 8):
        return "".join(str(random.choice(self.letters)) for _ in range(lenght))

# run the application
passgen = MixedPasswordGenerator()
print(passgen.generate_password(20))


