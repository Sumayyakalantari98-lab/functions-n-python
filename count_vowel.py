def count_vowel ():

    text = input("enter the text:")
    letters = ('a','i','e','o','u')
    count = 0

    for i in text:
       
        if i.lower() in letters :
             
              count = count + 1

    return count

result = count_vowel()
print(result)    