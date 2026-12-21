def celsius_to_farenheit(celsius):
    #defined function(param):
    farenheit = (celsius * 9/5) + 32
    #formula
    return farenheit
    #returning variable

Temp_f = celsius_to_farenheit(40)
#Variable=function(argument)
print(Temp_f)
#Print(variable)

for i in range(5): # Outer for loop (runs 3 times)
 for j in range(1,4):
  print(j)
 print()

 set_a = {1, 2, 3, 4,6}
set_b = {3, 4, 5}
difference_set = set_a.difference(set_b)
print(difference_set)

Num= int(input("Enter a number: "))
total=0
while Num > 0:
    digit = Num % 10
    if digit % 2 == 0:
        total += digit
    Num //= 10
print("Output:", total)
