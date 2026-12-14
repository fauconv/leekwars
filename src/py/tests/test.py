class Toto:
    def __str__(self):
        return "ma classe TOTO"

class Tata:
    def maFunc(self):
        return "rien dedans"

a = Toto()
print(type(a).__dict__)

b = Tata()
print(type(b).__dict__)
print(type(b).__dict__.items())
Debug.pause()