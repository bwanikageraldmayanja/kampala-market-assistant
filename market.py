produce = {
    'mango':{'Price':2500,'stock':15},
    'orange':{'Price':3000,'stock':30},
    'banana':{'Price':5000,'stock':10}
}

shopping_list = ['mango','banana','grapes', 'orange']

def calculate_bill (produce_item,customer_list):
    total_cost = 0

    for item in shopping_list:
        if item in produce:
            print (f"adding {item} to chart")
            total_cost += produce[item]['Price']
        else:
            print(f"Sorry we are out of stock for {item}")

    return(total_cost)

final_bill = calculate_bill(produce,shopping_list)

print(f"Your final bill is UGX {final_bill}")

