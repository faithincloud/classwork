# print welcom if the user is a python programing student
#print see you tomorow if user is a cyber securityy student
user="python student"
if user=="python student":
   print("welcome")
elif user=="python student":
    print("see you tomorow")
else:
    print("you are not welcome")

user=int(input())
if user>=60:
    print("you are a senior citizen")
elif user>=18 and user<=40:
    print("you are a youth")
elif user>=12 and user<=17:
    print("you are a teenager")
elif user<12:
    print("you are a child")
else: 
    print("Age out or rules")


# write a programmusing match statement
match user:
   case 60:
     print("you are a senior citizen")
   case 18:
     print("you are a youth")
   case 12:
     print("you are a teenager")
   case _:
      print("age out of rules")


