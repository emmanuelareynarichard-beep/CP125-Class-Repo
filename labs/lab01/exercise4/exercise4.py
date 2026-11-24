# Lab 01 Exercise 4: Dynamic Parking Rate
def get_hourly_rate(vehicle_type, hour):
    if vehicle_type=="Electric":
        price=hour*2
    elif vehicle_type=="Hybrid":
        if hour >=22 or hour<=6:
            price = hour*2
        else:
            price = hour*5
    else:
        price=hour*5
    return price
print()