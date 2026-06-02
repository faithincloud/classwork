#Global scope variable
username="Godwin"

#def countdown(n):
    #if n<=0:
       # print("done")
   # else:
        #print(n)
        #call the countdown back    
        #countdown(n-1)

#countdown(100)       


#def countup(n):
  #  if n>=1001:
       # print("done")
   # else:
        #print(n)
        #call the countdown back    
      #  countup(n+1)

#countup(900)       


#lambda function
x=lambda a, b: a+b
print(x(8,43))

#trippler
def trippler(n):
    return lambda y: y*n

xyz=trippler(3) #lambda Y: y*3
print(xyz(45))

def doubble(a):
    return lambda b: b*a-50

abc=doubble(2)
print(abc(30))


#nested function
def myparent():
    firstname=input("enter your first name:") # seen as nonlocal
    global lastname
    lastname=input("enter your last name:")
    age=5
    #nested function
    def nestedfunction():
        print("welcome to my first nested function")
        print(firstname, lastname)
        nonlocal age
        age="29"
    print(age)    
    # invke a nested function
    nestedfunction()     
print(username)

myparent()    
print(lastname)



