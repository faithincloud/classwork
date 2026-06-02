def newfunc(text):
    return text[::-1]
print(newfunc("my string text"))

def high_no(numbers):
    print(max(numbers))
high_no([88, 224, 79, 0, 10,29])    

def low_student():
    low_score = None
    low_name = ""
    for i in range(10):
        name = input("student name:")
        score = int(input("score"))
        if low_score is None or score<low_score:
                  low_score= score
                  low_name= name
print("student with the lowest score:")  
print(low_name , low_score)
low_student()
    
    