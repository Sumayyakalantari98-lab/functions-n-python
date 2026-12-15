def calculate_price():
     price = int(input("enter the product price:"))
     discount = float(input("enter the product discount" ))
     percent = price * discount/100
     total = price - percent
     return total
   
result = calculate_price() 
print(result)  

