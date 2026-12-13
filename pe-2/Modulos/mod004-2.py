#Calendar, trabalhando com funcoes relacionados ao Calendar

import calendar
from calendar import leapdays
from datetime import date

#print(calendar.calendar(2026))
#print(calendar.prcal(2026,4,2,12,6))

#Calendario para um mes especifico:
#print(calendar.month(2026,11,2,2))
#calendar.prmonth(2026,2)

#Funcao setfirstWeekday(), weekday() e weekheader():
#calendar.setfirstweekday(calendar.SUNDAY)
#calendar.prmonth(2026,11)

#print(calendar.weekday(2026,11,5))
#print(calendar.weekheader(8))

#Anos bissexto(isleap e leapdays):
#print(calendar.isleap(2020))
#print(leapdays(2010,2026))

#Metodos do objecto Calendar()
#c = calendar.Calendar(calendar.SEPTEMBER)
#for weekday in c.iterweekdays():
#    print(weekday, end="")

#c = calendar.Calendar(calendar.SEPTEMBER)
#for date in c.itermonthdates(2026,11):
#    print(date, end="\n")

c = calendar.Calendar(calendar.NOVEMBER)
#for iter in c.iterweekdays():
 #   print(iter, end="\n")

for date in c.monthdays2calendar(2026,11):
    print(date)