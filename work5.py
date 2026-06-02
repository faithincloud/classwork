i=0 # (restate the initial value from 1 to 0)
while i<=299:# (restate the initial value from 300 to 299)
     i+=1#(add and assign to update the value of i)
     if i==10: # i ==50:
        break  # continue
     elif (i % 2) ==0:# ((i % 2) ==0 for even n0 and (i % 2) ==1 for odd n0)
      print(i, end=" ")
     




text=" This is my text"
for char in text:
   if char=="i":
     continue
   if char=="m":
     break
   print(char)


   
# for loop on a listt object
fruits=["banana", "apple","orange","mango","cheery"]
for item in fruits:
    if item=="orange":
        continue
    print(item)


car={"name":"4 matti", "model":"glk 6","colour":"gray","year":"2022"}
car["name"]
for key in car:
   print(car[key])