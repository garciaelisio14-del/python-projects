#A natureza dos Strings em Python:
#word = 'Elisio'
#vazia = ""
#print(len(word), " " , len(vazia))
#print((word + vazia), ':', (word * 10)
from encodings import normalize_encoding
from zipimport import alt_path_sep

#ord():
#nome = "E"
#print(ord(nome))
#chr()
#print(chr(90))
#print(chr(34))

#Strings com sequencias:
#nome = "Elisio Garcia"
#for i in range(len(nome)):
#    print(nome[i] , end="")
#print()

#Iteracao:
#nome = "Elisio Garcia"
#for c in nome:
#    print(c , end="")

#Slices :
#alpha = "abcdefg"
#print(alpha[3:])
#print(alpha[-3:4])
#print(alpha[::2])
#print(alpha[4::])

#Operador in e not in:
#alphabet ="abcdefghijklmnopqrstuvwxyz"
#print("f" in alphabet)
#print("u" in alphabet)
#print("feh" in alphabet)
#print("fgi" not in alphabet)
#print("prqo" not in alphabet)

#Operacoes em Strings:
#print(min("abcdefghijklmASHNDCBNX"))
#t = 'ElisioAugustoGarcia'
#print('[' + min(t) + ']')
#n = [0, 1, 2]
#print(min(n))

#print(max("abcdefghijklmASHNDCBNX"))
#print("abcdefghijklmASHNDCBNX".index("de"))

#print(list("abrabcdefghijklmASHNDCBNX"))
#print("abcdefghijklmASHNDCBNXbbccd".count("b"))

#Metodos de Strings:
#nome = "eLISIOgaRCiA"
#print(nome.capitalize())
#print("aBEcdG".capitalize())

#print('[' + 'alpha'.center(10) + ']')
#print('[' + 'gamama'.center(20, '*') + ']')

#nome = "Garcia" -> endswith
#if nome.endswith("cia"):
  #  print("Parente")
#else:
#  print("Familiar")

#find()
#print("Elisio".find("is"))
#print("Princesa".find("n"))
#print("Kappa".find("a",2))
#print("Kappa".find("a",2,3))

#print("Elisio14".isalnum()) -> isalnum
#print("elisio".isalnum())

#print("Elisio14".isalpha())
#print("elisio".isalpha())-> isalpha

#isdgit
#print("2018".isdigit())
#print("ygdd23".isdigit())

#islower
#print("Elisio".islower())
#print("ELISIO".islower())
#print("elisio".islower())

#isspace
#print('\n'.isspace())
#print(". ".isspace())

#issuper
#print("MOO".isupper())
#print("kijkTT".isupper())

#join()
#print(",".join(["elisio","pi","rho"]))
#print("6".join(["elisio","pi","rho"]))

#lower
#print("ELISIO=60".lower())
#print("ElISio".lower())

#lstrip()
#print("[" + "tau".lstrip() + "]")
#print("www.cisco.com".lstrip("w."))
#print("pythonacademy.org".lstrip(".org"))

#replace()
#print("This is if!".replace("is","are"))
#print("Apple juice".replace("juice","water"))
#print("This is if!".replace("is","are",2))

#rfind()
#print("tau tau tau".rfind("ta"))
#print("tau tau tau".rfind("ta",9))

#rstrip()
#print("[" + "upsilom".rstrip() + "]")
#print("cisco.com".rstrip(".com"))

#split()
#print("phi chi\n psi".split())

#startsWith()
#print("Elisio".startswith("E",0,5))
#print("Angelica".startswith("E",0,5))

#strip()
#print("[" + "upsilom".strip() + "]")

#swapcase
#print("I Know that I KNow nothing".swapcase())

#title
#print("I Know that I KNow nothing".title())

#Upper()
#print("I Know that I KNow nothing".upper())

#Excecoes
#def bad_fun(n):
#    try:
#        return 1/n
#    except(ArithmeticError,ZeroDivisionError):
#        print("Não é possivel!")

#bad_fun(0)

#def bad(n):
#    return 1/n

#try:
#    bad(0)
#except ArithmeticError:
#    print("Operação Invalida!")

def bad_fun(n):
    raise ZeroDivisionError
try:
    bad_fun(0)
except ArithmeticError:
    print("What's!")

import math
x = float(input(" Digite um numero :"))
assert x >= 0.0
x = math.sqrt(x)
print(x)