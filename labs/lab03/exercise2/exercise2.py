# Lab 03 Exercise 2: Subway Station Hop Counter
stations = ["Central", "Marina", "Bukit", "Orchard", "Sentosa"]
def find_station(stations,stations_name):
    for i in range(len(stations)):
        if stations[i]==stations_name:
            return i
        else:
            return -1

def count_stops(station,start,end):
    start = find_station(stations,start)
    end = find_station(stations,end)
    if start ==-1 or end ==-1:
        return -1
    else:
        stops = start-end
        return abs(stops)