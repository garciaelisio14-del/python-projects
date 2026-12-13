#Funcao relacionada a data e hora:

#Como obter a data local actual e criar objectos de data:

from datetime import date, datetime, timedelta

import time



#tday = date.today()
#mData = date(2002, 11, 5)
#print(tday, "\n" ,mData)
#print(tday.year)
#print(tday.day)
#print(tday.month)

#Criacao de um objecto de data a partir de um timestamp
#import time
#timestamp = time.time()
#d = date.fromtimestamp(timestamp)
#print("Timestamp:",timestamp,"data:",d)

#Criacao de Objectos de dados usando o formato ISO:
#metodo replace:
#data = date(2002,11,5)
#print(data)
#d = data.replace(year=2026, month=5,day=17)
#print(d)

#metodo weekday()
#data = date(2002,11,5)
#print(data.weekday())
#print(data.isoweekday())

#timestamp = 1572879180
#print(time.ctime(timestamp))
#print(time.ctime())

#As funcoes gmtime() e localtime()
#timestamp = 1572879180
#print(time.gmtime(timestamp))
#print(time.localtime(timestamp))

#As funcoes asctime() e mktime()
#timestamp = 1572879180
#st = time.gmtime(timestamp)
#print(time.asctime(st))
#print(time.mktime())

#Metodos que retornam data e hora actuais:
#print("Hoje:", datetime.today() , "agora:", datetime.now(), ":" ,datetime.utcnow() )
#Como Obter um timestamp:
#dt = datetime(2026,5,18,10,14,45,54)
#print("Timestamp:",dt.timestamp())

#Formatacao de dados e hora
#d = date(2026,5,18)
#t = time.time()
#dt = datetime(2020,11,4,14,53)
#print(dt.strftime("%y|%B|%d %H:%M:%S"))

#A funcao strftime() no modulo time
#timestamp = 1572879180
#st = time.gmtime(timestamp)
#print(time.strftime("%y/%m/%d %H:%M:%S",st))

#O metodo strptime()
#dt = datetime(2020,11,5,14,54,34)
#print(datetime.strptime(dt ,"%y|%B|%d %H:%M:%S"))

#Operacoes de dados e hora:
#d1 = date(2026,11,5)
#d2 = date(2002,11,4)
#print(d1 - d2)
#dt = datetime(2020,11,5,14,54,34)
#dt1 = datetime(2002,11,5,13,50,14)
#print(dt - dt1)

#Criando objectos timedelta
delta = timedelta(2,2,3)
print(delta.days, ":" ,delta.seconds,":",delta.microseconds)
delta2 = delta *  2
print(delta2)
d = date(2026,5,18) + delta2
print(d)
dt = datetime(2002,11,5,13,50,14) + delta2
print(dt)