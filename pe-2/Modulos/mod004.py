#Compreensão de Lista
#num = []
#for ex in range(6):
#    num.append(10**ex)
#    print(ex, "<-->", num)
from asyncio import streams

#num = [10**ex for ex in range(6)]
#lista = [1 if x % 2 == 0 else 0 for x in range(10)]
#print(num, "<--->", lista)

#for i in [1 if x % 2 == 0 else 0 for x in range(10)]:
#    print(i, end="\t")
#for v in (1 if x % 2 == 0 else 0 for x in range(10)):
#    print("-->", v , end="\t")

#Função Lambda
#sqr = lambda x : x * x
#for a in range(-2, 3):
#    print(sqr(a), end="\n")

#def print_f(args, fun):
#    for x in args:
#        print('f(', x ,') = ', fun(x), sep="")

#def poly():
#    print_f([x for x in range(-2,3)], lambda x: 2 * x ** 2 - 4 * x + 2)
#poly()

#lambda e a funçao map():
#list_1 = [1 if x % 2 == 0 else 0 for x in range(9)]
#list_2 = list(map(lambda x: 2 ** x, list_1))
#print(list_2)
#for x in map(lambda x : x * x, list_2):
#    print(x, end="")
#    print()

#lambdas e a funcao filter:
#from random import seed,randint
#seed()
#data = [randint(-10,10) for x in range(5)]
#filtered = list(filter(lambda x: x > 0 and x % 2 == 0, data))
#print(data)
#print(filtered)

#Arquivos(fluxos de arquivo, processamento de arquivo, diagnostico de problemas de fluxo)

#try:
#    streams = open("/home/elisiogarcia/Documentos/BIG_DATA/tap.txt","r")
#    streams.close()
#except Exception as exc:
#    print("Erro!",exc)

#Fluxos pré-abertos
#import errno

#try:
#    s = open("/home/elisiogarcia/Documentos/BIG_DATA/tap.txt","rt")
#    s.close()
#except Exception as exc:
#    if exc == errno.ENOENT:
#        print("Não existe!")
#    elif exc == errno.EMFILE:
#        print("Muitos ficheiros abertos!")
#    else:
#        print("Nenhuma",exc)

#from os import strerror
#try:
#    s = open("/home/elisiogarcia/Documentos/BIG_DATA/tap.txt", "rt")
#    s.close()
#except Exception as exc:
#    print("Invalido",strerror(exc))

#Trabalhando com arquivos reais:
#readline
#from os import strerror
#try:
#    charact_ = line_count = 0
#    streams = open("/home/elisiogarcia/Documentos/BIG_DATA/tap.txt","rt")
#    line = streams.readline()
#    while line != "":
#        line_count = 1

#        for chr in line:
#           print(chr, end="")
#           charact_ += 1
#           line = streams.readline()
#           streams.close()

#           print("\n\n :",charact_)
#           print("\n\n :",line_count)
#except IOError as e:
#        print("\n",strerror(e))

#readlines
#streams = open("/home/elisiogarcia/Documentos/BIG_DATA/tap.txt","rt")
#print(streams.readlines(20))
#print(streams.readlines(20))
#streams.close()

#from os import strerror

#try:
#    ccnt = lent = 0
#    s = open("/home/elisiogarcia/Documentos/BIG_DATA/tap.txt","rt")
#    line = s.readlines(20)

#    while len(line) != 0 :
#         for lines in line:
#             lent +=1
#             for ch in line:
#                print(ch, end="")
#                ccnt += 1
#                lines = s.readlines(10)
#                s.close()
#                print("\n\n", ccnt)
#                print("\n\n", lent)
#except IOError as e:
#    print(strerror(e))

#Lidando com arquivos de texto: write()
#from os import strerror
#try:
#    file = open("/home/elisiogarcia/Documentos/BIG_DATA/tap.txt","wt")
#    for i in range(10):
#        file.write("line#" + str(i + 1) + "\n")
#    file.close()
#except IOError as ex:
#    print(".....", strerror(ex))

#BiteArray
#data = bytearray(10)
#for i in range(len(data)):
#    data[i] = 10 - i
#for b in data:
#    print(hex(b))

#from os import strerror, write

#data = bytearray(10)
#for i in range(len(data)):
#    data[i] = 10 + i
#try:
#    bf = open("/home/elisiogarcia/Documentos/BIG_DATA/tap.txt","wt")
#    bf = write(data)
#    bf.close()
#except IOError as ex:
#    print(strerror(ex))

#from os import strerror
#try:
#    binary = open("/home/elisiogarcia/Documentos/BIG_DATA/tap.txt","r+b")
#    data = bytearray(binary.read(5))
#    binary.close()
#    for b in data:
#        print(hex(b), end="")
#except IOError as exec:
#    print(strerror(exec))


#Intenção com o sistema Operacional:
#import os
#print(os.uname())
#print(os.name)

# criacao de directorios no python:
#import os
#os.mkdir("/home/elisiogarcia/Documentos/Elisio")
#print(os.listdir())

#criacao de directorios recursivos:
#import os
#os.makedirs("home/elisiogarcia/Documentos/Elisio1")
#os.chdir("Elisio1")
#print(os.getcwd())
#os.chdir("Elisio1")
#print(os.getcwd())

import os
#os.mkdir("/home/elisiogarcia/Documentos/Elisio")
#print(os.listdir())
#os.rmdir("/home/elisiogarcia/Documentos/Elisio")
#print(os.listdir())

#val = os.system("home/elisiogarcia/Documentos/")
val = os.system("mod001.py")
print(val)