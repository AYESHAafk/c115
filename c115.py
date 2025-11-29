from datetime import date,datetime

print("TODAYS DATE IS : ",date.today() )
print("current time and date is: ",datetime.now())
print("\n\n\n\n\n")

import random
import time

def getrdate(stdate,enddate):
    print("print random date between ",stdate,"and",enddate)
    rgen=random.random()
    dateformat='%d/%m/%y'
    sttime=time.mktime(time.strptime(stdate,dateformat))
    endtime=time.mktime(time.strptime(enddate,dateformat))
    rtime=sttime+rgen*(endtime-sttime)
    rdate=time.strftime(dateformat, time.localtime(rtime))
    return rdate

print("random date = ", getrdate("1/1/2000","28/11/2025"))
