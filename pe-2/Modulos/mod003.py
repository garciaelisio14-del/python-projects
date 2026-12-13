#POO
#Variaveis de Instancia
#class Example:
#    def __init__(self,val = 1):
#        self.first = val
import code

#example_Object = Example()
#print(example_Object.__dict__)

#Variaveis de Classe:
#class Example:
#    counter = 0
#    def __init__(self,val=1):
#        self.first = val
#        Example.counter += 1
#example_class = Example
#print(example_class.__dict__, "--", example_class.counter)

#Confirmando a existencia de um atributo:
#class Exam:
#    def __init__(self,val):
#        if val % 2 != 0:
#            self.a = 1
#        else:
#            self.b = 1
#Example = Exam()
#print(Example.a)
#if hasattr(Example,'b'):
#    print(Example.b)

#class Exam:
#    attr = 1

#print(hasattr(Exam,'attr'))
#print(hasattr(Exam,'pop'))

#Metodos:
#class Exam:
#    def method(self):
#        print("Method!")

#obj = Exam
#obj.method()

#class Exam:
#    def other(self):
#        print("Other!")
#    def method(self):
#        self.other()

#obj = Exam()
#obj.method

#A vida interior das Classes e dos Objectos:
#class Exam:
#    varia = 1
#    def __init__(self):
#        self.varia = 2
#    def method(self):
#        pass
#    def header(self):
#        pass

#obj = Exam()
#print(obj.__dict__)
#print(Exam.__dict__)

#class Exam:
#    pass
#print(Exam.__module__)
#obj = Exam()
#print(obj.__module__)

#class Exam:
#    pass
#print(Exam.__name__)
#obj = Exam()
#print(type(obj).__name__)

#class Exam:
#    def __init__(self,name,galaxy):
#        self.name = name
#        self.galaxy = galaxy
#    def __str__(self):
#        return self.name + 'in' + self.galaxy
#Sun = Exam("Sun", "Malky")
#print(Sun)

#Herança:
#class vehicle:
#   print("SuperClasse...")
#    pass
#class landVehicle(vehicle):
#    pass
#class trunkVehicle(landVehicle):
#    pass

#her = trunkVehicle()


#issUbclass():
#class vehicle:
#   pass
#class landVehicle(vehicle):
#    pass
#class trunkVehicle(landVehicle):
#    pass

#for cls1 in [vehicle, landVehicle,trunkVehicle]:
#    for cls2 in [vehicle, landVehicle,trunkVehicle]:
#        print(issubclass(cls1,cls2), end="\t")

#instance()
#class vehicle:
#   pass
#class landVehicle(vehicle):
#    pass
#class trunkVehicle(landVehicle):
#   pass

#my_veh = vehicle()
#my_land = landVehicle()
#my_trunk = trunkVehicle()

#for cls1 in [vehicle, landVehicle, trunkVehicle]:
#    for cls2 in [vehicle, landVehicle, trunkVehicle]:
#        print(isinstance(cls1,cls2), end="\t")

#Operador is:
#class SampleClass:
#    def __init__(self,val):
#        self.val = val
#Object1 = SampleClass(0)
#Object2 = SampleClass(2)
#print(Object1 is Object1)

#class Super:
#    sup_var = 1
#class Sub(Super):
#    sub_var = 2

#Obj = Sub()
#print(Obj.sub_var)
#print(Obj.sup_var)

#Substituicao(overriding):
#class Level1:
#    var = 100
#    def fun(self):
#        return 101
#class Level2(Level1):
#    var = 200
#    def fun(self):
#        return 201
#class Level3(Level2):
#   pass
#Obj = Level3()
#print(Obj.var,Obj.fun())


#Criar a Própria execeção:

#class MyZeroDivisionError(ZeroDivisionError):
 #   pass
#def do_the_division(mine):
#    if mine:
#        raise MyZeroDivisionError("Some worse news!")
#    else:
#        raise MyZeroDivisionError("Some bad news!")

#for node in [0,1]:
#    try:
#        do_the_division(node)
#    except MyZeroDivisionError:
#        print("Divisao por zero!")
#    except ZeroDivisionError:
#        print("Divisao....")

class PizzaError(Exception):
    def __init__(self,pizza,message):
        Exception.__init__(self, message)
        self.pizza = pizza
class TooMuchClassError(PizzaError):
    def __init__(self,pizza = 'waka',chesse = '> 100', message = ''):
        PizzaError.__init__(self,pizza, message)
        self.chesse = chesse
def make(pizza,cheese):
            if pizza not in ["Elisio","Garcia","Lady"]:
                raise PizzaError
            if cheese > 100:
                raise TooMuchClassError

for (pz, ch) in [("Eli",10),("Gar",10),("Aug",10)]:
    try:
        make(pz,ch)
    except TooMuchClassError as tmce:
        print(tmce , ':', tmce.chesse)
    except PizzaError as pe:
        print(pe, ':', pe.pizza)