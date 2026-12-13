#Importacao:
#import math
#import sys
##print(math.sinh(math.pi / 2))

#from math import sin,pi
#from math import *
#num = int(input("Insira um número inteiro :"))
#print(sin(pi/num))

#Palavra-chave "as":
#import math as m
#print(m.sqrt(numbers))
#print(m.factorial(numbers))

#from math import pi as PI, sinh as sine
#print(sine(PI/4))


#Modulos Python Selecionados ->
#Trabalhando com modulos padrao:
#import  math
#for name in dir(math):
#    print(name, end="")
#   print()

#Funcoes selecionadas do modulo de matematica:
#Trigonometria-
#from math import pi, radians, degrees,sinh,cos,tan,asinh
#ad = 90
#ar = radians(90)
#ad = degrees(ar)
#print(ad == 90)
#print(ar == pi)
#print(sinh(ar)/cos(ar) == tan(ar))
#print(asinh(sinh(ar)) == ar)

#Exponenciacao:
#from  math import e, exp, log
#import random
#num = int(input("Digite um valor :"))
#n = random.randint(1,num)
#print(pow(e,1) == exp(log(e)))
#print(pow(2,2) == exp(2 * log(2)))
#print(log(e,e) == exp(0))

#Funcoes selecionadas do modulo aleatorio:
#from random import random, seed, randint, randrange,choice, sample
#for i in range(5):
#    print(random(0))

#seed(0)
#for i in range(5):
#    print(random())

#print(randrange(1), end='')
#print(randrange(0,10,1), end='')
#print(randrange(0,8), end='')
#print(randint(0,34), end='')
#print()
#for i in range(10):
#    print(randint(i,10), end="")

#my_list = [1,2,3,4,5,6,7,8,9,10]
#print(choice(my_list))
#print(sample(my_list,5))
#print(sample(my_list,10))


#Função Plataform:
from platform import platform, machine,processor,system,version, python_implementation, python_version_tuple
#print(platform())
#print(platform(1))
#print(platform(0,1))

print(machine(), "" , processor(), "", system(),"" ,version(),)
print()
print(python_implementation())
print()
for ver in python_version_tuple():
    print(ver)