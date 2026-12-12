'''
6. Shopping Cart and Checkout
Intermediate
Concepts: Loops, conditions, functions, lists, dictionaries
Requirements
 Store products and prices.
 Allow customers to add items and quantities.
 Calculate item-wise and total costs.
  Apply discounts based on purchase value.
 Generate a final bill.
Bonus: Implement removing an item and checking product availability.

'''
products = {
    "laptop": 50000,
    "mouse": 500,
    "keyboard": 1500,
    "headphones": 2000
}
for product,price  in products.items():
    print(f"product : {product} - price : {price}")

#product_select=input("enter your product name : ")
#product_quantity=int(input("enter the quantity of product :"))

def apply_discount(bill):
    if bill>=10000:
        discounted_bill=bill*10/100
        final_bill=bill-discounted_bill
    elif bill>=5000:
        discounted_bill=bill*5/100
        final_bill=bill-discounted_bill
    else:
        print("no discount")
        final_bill=bill
    return final_bill

cart = {}
total=0
while True:
    product_select=input("enter your product name : ").lower()
    if product_select=="done":
        break
    product_quantity=int(input("enter the quantity of product :"))
    #if product_select=="done":
        #break
    if product_quantity<=0: 
        print("you have to select atleast one quantity")
        continue
    if product_select in products:
       price=products[product_select]
       print(f"product : {product_select}")
       print(f"quantity: {product_quantity}")
#
    else:
         print("product not available")
         continue
    item_total=price*product_quantity
    print(item_total)
    total += item_total
    cart[product_select] = product_quantity
print(f"orignal_bill: {total}")
final_bill= apply_discount(total)
print(f"your cart :{cart}")

print(f"final bill after discount : {final_bill}")


des = input("Do you want to remove any product from cart? (yes/no): ").lower()
if des == "yes":
    remove_item = input("Enter item name to remove: ").lower()
    if remove_item in cart:
        del cart[remove_item]
        print(f"{remove_item} removed from cart!")
    else:
        print("Item not found in cart.")
print("Updated cart:", cart)

total=0
for product,quantity in cart.items():
    total+=products[product]*quantity
final_bill = apply_discount(total)
print(f"Updated original bill: Rs. {total}")
print(f"Updated final bill: Rs. {final_bill}")

#
    





#cart = {}
#cart[product_select] = product_quantity


#
