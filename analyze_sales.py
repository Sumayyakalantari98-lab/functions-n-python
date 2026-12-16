def analyze_sales (salse):

    total = sum(salse.values())
    avearge = total/len(salse)
    maximum = max(salse.values())
    minimum = min(salse.values())

    print("the total is:",total)
    print("the avearge is:",avearge)
    print("the maximum is:",maximum)
    print("the minimum is:",minimum)

sales = {
    "saturday": 100 ,
     "sunday" : 560 ,
     "Monday" : 482 ,
     "Tuesday": 975 ,
     "Wednesday": 1000 ,
     "Thursday": 7301 ,

}

result = analyze_sales(sales)
print(result)
 