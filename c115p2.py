def hotel(nights):
    10000*nights

def plane (km):
    200*km

def rides(days):
    500*days

def total(nights,km,days):
    return hotel(nights)+ plane(km)+rides(days)

nights=int(input("enter the number of nights"))
km=int(input("enter the number of km"))
days=int(input("enter the number of days"))

print(total(nights,km,days)+"is yoor total trip expention")
        