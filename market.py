produce = {
    'mango':{'Price':2500,'stock':15},
    'orange':{'Price':3000,'stock':30},
    'banana':{'Price':5000,'stock':10}
}

shopping_list = ['mango','banana','grapes', 'orange']

total_cost = 0

for item in shopping_list:
    if item in produce:
        print (f"adding{item} to chart")
        total_cost += produce[item]['Price']
    else:
        print(f"Sorry we are out of stock for {item}")

print(f"Your Total bill is UGX {total_cost}")

