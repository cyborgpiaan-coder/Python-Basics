print(" Welcome to Riaan's Café")
print("Menu:")
print("1. Pizza  - ₹200")
print("2. Burger - ₹150")
print("3. Pasta  - ₹120")
print("4. Coffee - ₹100")
Customer_Item=int(input("Which Items Do You Want To Order 1 To 4: "))
Customer_Quantity=int(input('How Much Quantity Do You Want'))
if Customer_Item == 1 :
    total = 200 * Customer_Quantity
elif Customer_Item == 2  :
    total = 150 *   Customer_Quantity
elif Customer_Item == 3:
    total =  120 * Customer_Quantity
else :
    total= 100 * Customer_Quantity
print("Your Total Bill Is", total,"Ruppes")