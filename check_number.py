def check_number() :
   
   number = int(input("enter your number:"))
   if number % 2 == 0 :
      print("the number is even")

   else:
      print("the number is odd")

      return number 

result = check_number()   