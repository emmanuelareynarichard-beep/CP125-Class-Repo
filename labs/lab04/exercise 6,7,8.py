#exercise 6:Overdraft days
def find_overdraft_days(starting_balance,transactions):
    overdraft_days = []
    balance = starting_balance
    for item in range(len(transactions)):
        balance += transactions[item]
        if balance < 0:
            overdraft_days.append(item)
    return overdraft_days
        
print(find_overdraft_days(100,[-50, -80, -10, 200, -300]))
print(find_overdraft_days(50,[20,-10]))
print(find_overdraft_days(0,[-1,1,-1]))

#exercise 7: Longest Dry Spell
def get_dry_spells(readings):
    dry_spells_list = []
    current_dry_spells = 0
    for item in range(len(readings)):
        if readings[item] == 0:
            current_dry_spells +=1
        else:
            if current_dry_spells > 0:
                dry_spells_list.append(current_dry_spells)
                current_dry_spells = 0
    if current_dry_spells > 0:
        dry_spells_list.append(current_dry_spells)
    return dry_spells_list

def find_longest_dry_spell(readings):
    rainfall_readings = (get_dry_spells(readings))
    if len(rainfall_readings) == 0:
        return 0
    else:
        return max(rainfall_readings)

print(get_dry_spells([0, 0, 5, 0, 0, 0, 2, 0]))
print(find_longest_dry_spell([0, 0, 5, 0, 0, 0, 2, 0]))
print(get_dry_spells([0, 4, 0, 0]))
print(find_longest_dry_spell([0, 4, 0, 0]))
print(get_dry_spells([0, 0, 0]))
print(find_longest_dry_spell([0, 0, 0]))
print(get_dry_spells([1, 2]))
print(find_longest_dry_spell([1, 2]))

#exercise 8 : Personal Bests
def find_personal_bests(seconds):
    if len(seconds)==0:
         return []
    personal_best_list = [0]
    personal_best = seconds[0]
    for item in range(len(seconds)):
        if seconds[item]<personal_best:
             personal_best_list.append(item)
             personal_best = seconds[item]
    return personal_best_list

print(find_personal_bests([60, 50, 55, 52]))
print(find_personal_bests([60, 58, 59, 55, 55, 57]))
print(find_personal_bests([50, 52, 54]))
print(find_personal_bests([]))