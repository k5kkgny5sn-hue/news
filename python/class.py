item1_price = float(input("Enter price of item 1:"))
item1_Quantity = int(input("Enter Quantity of item 1:"))

item2_price = float(input("Enter price of item 2:"))
item2_Quantity = int(input("Enter Quantity of item 2:"))

item3_price =float(input("Enter price of item 3:"))
item3_Quantity =int(input("Enter Quantity of item 3:"))






#calculate total for each item
total1 = item1_price * item1_Quantity 
total2 = item2_price * item2_Quantity
total3 = item3_price * item3_Quantity                                                                                                                                                                              

#Grand Total
Subtotal = total1 + total2 + total3 

#Vat (5%)
vat = Subtotal * 0.05
grand_total = Subtotal + vat

print("\n ---- MINI SHOPPING BILL SYSTEM ----")
print("Item 1:", item1_price)
print("Item1_Quantity:", item1_Quantity)
print("Item 2:", item2_price)
print("item2_Quantity:", item2_Quantity)
print("Item 3:", item3_price)
print("Item3_Quantity:", item3_Quantity)
print(total1)
print(total2)
print(total3)
print(Subtotal)
print(vat)
print(grand_total)
