# Lab 04 Exercise 1: Above the Class Average
def count_above_average(marks):
    more_than_average=[]
    average=sum(marks)/len(marks)
    for item in marks:
        if item > average:
            more_than_average.append(item)
            print (len(more_than_average))
count_above_average([60, 80, 70, 90])
count_above_average([50, 50, 50])
count_above_average([40, 100, 70])
count_above_average([])