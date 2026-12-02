shelf = {"Apple": 5, "Orange": 4, "Banana": 3}
cabinet = {"Drawer": 1, "Handle": 2, "Clothes": 3}

def apply_discount(number):
    if number >= 15:
        return number * 0.90
    return number

total_bill = 0

while True:
    print(f"Menu: {shelf}")
    cart = input("What would you like to order? ").strip().title()

    if cart not in shelf:
        print("Not on the shelf")
    else:
        total_bill += shelf[cart]
        print(f"Ordered {cart}, your current bill is {total_bill}")

    program_end = input("Type 'done' if you are finished, or press Enter to keep shopping: ").strip()
    if program_end.lower() == "done":
        break

final_bill = apply_discount(total_bill)
print(f"Total bill: {final_bill:.2f}")
