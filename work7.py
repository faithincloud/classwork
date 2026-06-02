#arbituary keywords argumrnt
def childrenname(**children):
    # children is treated as a dictionary object
    print(children["thirdchild"])

#invoking function above
childrenname(firstchild="ibukun elizabeth", secondchild="matt will", thirdchild="john brick")    
 # create a function to accept list of car naME AND models using arbituary key word arguments
def carnamesandmodels(**cars):
   # print(cars["car1"]["name"])
   for car in cars:
       if cars[car]["name"] =="4 matic":
          continue
       
       print(cars[car]["name"])

       

carnamesandmodels(car1={"name":"camry", "model":"2023"},
                     car2={"name":"4 matic", "model":"glk 350"},
                     car3={"name":"tesla", "model":"2025"})

# return statment iin python functiion
def sumnum(*numbs):
    total=0
    for num in numbs:
        total+=num
    return total #rturn the result in this function
    # any code arte return will not be executed
    print("the total is",total)
    
result = sumnum(43,21,45,78,35)  
print(result)  




