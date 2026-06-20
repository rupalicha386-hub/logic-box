
'''# match case
a = int(input("enter food : "))

match a:
   case 1:
      print("pizza")
   case 2:
      print("burger")
   case 3:
      print("momos")
   case 4:
      print("hotdog")
   case 5:
      print("pasta")
   case 6:
      print("noodles")
   case 7:
      print("soup")
   case 8:
      print("taco")
   case 9:
      print("french fries")
   case 10:
      print("sandwich")
   case _:
      print("Invalid choice")'''




'''# while loop

# WAP to print even num bte 1 to R.
R = int(input("enter a number: "))
u = 1

while u <= R:
   if u % 2 == 0:
      print(u)
   u += 1'''


'''# WAP to print odd num bte 1 to U.
U = int(input("enter a number:"))
r = 1

while r <= U:
   if r % 2!=0:
            print(r)
            
   r +=1'''





'''# for loop
syntax--
for variable in iterator/collection:
        body'''




''' range ()
range([start],end ,[step])
[start]-by default - 0(optional)
end - madetory
 
range(20)
range(1,20)
range(1,20,2)'''

'''for u in range(1,20,2):
   print(u)'''

   
'''# wap to print 20 to 1:'''

'''for u in range(1,40):
   if u%2==0:
      print(u)'''


'''#wap to print table.
for u in range(1,11):
                  print("21*",u, "=",21*u)'''




'''# wap to print table.
for r in range(1,11):
                  print("18*",r, "=",18*r)'''
      


      
'''# control statement
#jump statement
break-to stop the iteration
continue - to skip iteration
pass - it is a placholder'''

'''u = 1
while u<=10:
       if u==5:
               continue
       print(u)
       u+=1'''
       
         
'''for u in range (1,10):
    if u==5:
            pass

    print(u)'''
'''for r in range (1,20):
    if r==5:
           continue

    print(r)'''


'''# nested loop
u = int(input("enter number"))
for r in range(1,11):
    print(u,"*",r,"=",u*1)'''

'''u1= int(input("enter a num : "))
u2= int(input("enter end number : "))

for u in range(u1,u2+1):
    for r in range(1,11):
        print(u,"*",r,"=",u*r)'''




'''#sqr pattern

for r in range(1,6):
    for j in range (1,5):
        print("*",end=" ")

    print()'''



'''for r in range(1,10):
    for j in range (1,9):
        print("*",end= " ")

    print()'''


'''for r in range(1,6):
    for j in range (r):
        print("*",end= " ")

    print()'''


'''for r in range(6,0,-1):
    for j in range (r):
        print("*",end= " ")

    print()'''



'''#1. A year is a leap yaer.

year = int(input("enter a year: "))


if  ( year % 4 == 0 and year % 100 !=0):
    print(year, "is a leap year")
else:
    print(year, " is not a leap year")'''



'''#2. find the factorial of a number using while loop.

num = int(input("enter number:"))
fact = 1

while num > 0:
    fact *= num
    num -= 1

print ("factorial =", fact)'''



'''#3. count vowels in a string.

text = input("enter a string:")
count = 0

for ch in text.lower():
     if ch in "aeiou":
         count += 1
print("vowels =" ,count)'''


'''#4. find the largest number in a list.

number = [22,12,23,43,55,25,34]

print("largest=", max(number))'''


'''#5. find the smallest number in a list.

number = [12,22,13,33,23,21,28,30]

print("smallest=", min(number))'''


'''#6. count positive,negative and zero values in a list.


number =[5, -3,0,4,-1,0,1,2]
pos = neg = zero = 0

for n in number:
    if n > 0:
        pos += 1
    elif n < 0:
        neg +=1
    else:
        zero += 1

print("positive:", pos)
print("negative:", neg)
print("zero:", zero)'''


'''#7.find the second lergest number in a list.

number =[22,12,23,43,55,25,34]

number.sort()
print("second largest=", number[-2])'''



'''#8. find the all factors of a number.

num = int(input("enter number: "))

for i in range(1, num + 1):
    if num % i == 0:
        print(i)'''


'''#9.count uppercase and lowercase latter.

text = input("enter a string:")

upper = lower = 0

for ch in taxt:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    
print("uppercase:", upper)
print("lowercase:",lower)'''


'''#10. remove duplicates from a list.

number =[1,2,2,3,4,4,5]

unique = list(set(number))

print(unique)'''



'''#11.  find the frequency of each character in a string.

text =input("enter a string: ")

for ch in set(text):
    print(ch, ":", text.count(ch))'''


'''#12. print numbers divisible by both 3 and 5 from 1 to 100

for i in range (1, 101):
    if i % 3 == 0 and i % 5 == 0:
        print(i)'''


            
















































