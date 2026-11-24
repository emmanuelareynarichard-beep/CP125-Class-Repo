# Lab 01 Exercise 2: Camping Logistics
import math
def calculate_tent_cost(participants,tent_capacity,tent_price):
    num_tent = participants/tent_capacity
    num_tent=math.ceil(num_tent)
    total_price = num_tent*tent_price
    return total_price
print(calculate_tent_cost(12,4,100))
print(calculate_tent_cost(13,4,100))