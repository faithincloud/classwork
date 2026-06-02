def myfirstfunction(name, age):
    print("welcome to my first pfthon function class")
    print("this is my second print statement in my first function")
    print("my name is "+ name + " i am", age) #use , before age it is an integer
# calling/invoking the function    
myfirstfunction("roe", 18)  #positional argument  
def daytoday():
    print("today is thursday")
daytoday()    
myfirstfunction(age=10, name= "june")# key word argument
# function to sum two numbers
def sumtwonum(a, b):
    print("the sum is", a+b)
#invoke
sumtwonum(34,98)    
sumtwonum(7, 3)
# arbituary function to set sum of numbers
def sumnum(*numbs):
    print(numbs)

def sumnum(*numbs):
    total=0
    for num in numbs:
        total+=num
        print("the sum of the numbers", total)

sumnum(23,4)

def sumnum(*numbs):
   total=1
   for num in numbs:
        total*=num
        print("the sum of the numbers", total)

sumnum(9, 2)        

# function to determine length of any object
def findlenth(obj):
    objlen=0
    for i in obj:
        objlen+=1
    print("the lenght of the obj is", objlen)

findlenth("my str test")
findlenth(["mango", "apple", "orange"])
findlenth({"name":"jude", "gender":"male"})




