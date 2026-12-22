#Exercise 6
def find_overdraft_days(balance, transactions):
    overdraft_days = []

    for i in range(len(transactions)):
        balance += transactions[i]

        if balance < 0:
            overdraft_days.append(i)
    
    return overdraft_days

#Exercise 7
def get_dry_spells(rainfall):
    dry_spells = []
    count = 0

    for rain in rainfall:
        if rain == 0:
            count += 1
        else:
            if count > 0:
                dry_spells.append(count)
                count = 0

    if count > 0:
        dry_spells.append(count)
    
    return dry_spells

def find_longest_dry_spell(rainfall):
    dry_spells = get_dry_spells(rainfall)

    if len(dry_spells) == 0:
        return 0
    
    return max(dry_spells)

#Exercise 8
def find_personal_bests(times):
    personal_bests = []

    if len(times) == 0:
        return personal_bests
    
    best_time = times[0]
    personal_bests.append(0)

    for i in range (1, len(times)):
        if times[i] < best_time:
            personal_bests.append(i)
            best_time = times[i]
    
    return personal_bests