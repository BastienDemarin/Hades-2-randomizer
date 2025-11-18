import random

OATH = {
"pain" : {"value" : [1,2,3], "cost" : [1,3,5]},
"grit" : {"value" : [1,2,3], "cost" : [1,2,3]},
"wards" : {"value" : [1,2], "cost" : [1,2]},
"frenzy" : {"value" : [1,2], "cost" : [3,6]},
"hordes" : {"value" : [1,2,3], "cost" : [1,2,3]},
"menace" : {"value" : [1,2], "cost" : [1,3]},
"return" : {"value" : [1,2], "cost" : [1,2]},
"fangs" : {"value" : [1,2], "cost" : [2,5]},
"scars" : {"value" : [1,2,3], "cost" : [1,2,4]},
"debt" : {"value" : [1,2], "cost" : [1,2]},
"shadow" : {"value" : [1], "cost" : [2]},
"forfeit" : {"value" : [1], "cost" : [3]},
"time" : {"value" : [1,2,3], "cost" : [1,3,6]},
"void" : {"value" : [1,2,3,4], "cost" : [1,2,3,5]},
"hubris" : {"value" : [1,2], "cost" : [1,2]},
"denial" : {"value" : [1], "cost" : [2]},
"rivals" : {"value" : [1,2,3,4], "cost" : [2,5,8,12]},
}

def random_combination_for_target(target, max_attempts=500000):
    data = OATH
    names = list(data.keys())
    
    for _ in range(max_attempts):
        combo_cost = {}
        combo_value = {}
        total_cost = 0
        
        random.shuffle(names)
        
        for name in names:
            # possibilité de ne rien prendre
            choices = list(zip(data[name]["cost"], data[name]["value"])) + [(0, 0)]
            cost, value = random.choice(choices)
            
            # on ne dépasse pas la cible
            if total_cost + cost <= target:
                total_cost += cost
                combo_cost[name] = cost
                combo_value[name] = value
            
            # si on atteint la cible : on renvoie le résultat nettoyé
            if total_cost == target:
                combo_value = {k: v for k, v in combo_value.items() if v > 0}
                combo_cost = {k: combo_cost[k] for k in combo_value.keys()}
                return combo_value, combo_cost, total_cost
    
    return None, None, 0  # pas trouvé

def draw_basic_fear(lower_bound, upper_bound):
    if lower_bound == upper_bound:
        fear_level = upper_bound
    else:
        fear_range = upper_bound - lower_bound
        fear_level= random.choice([x + lower_bound for x in list(range(fear_range))])

    return fear_level



if __name__ == "__main__":
        target = 28
        values, costs, total = random_combination_for_target(target)
        print(values)