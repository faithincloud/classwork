student_score=int(input())
if student_score>=80:
   print("excellent")
elif student_score>=70 and student_score<=79:
   print("credit")
elif student_score>=60 and student_score<=69:
   print("merit")
elif student_score>=50 and student_score<=59:
   print("pass")
elif student_score<50:
   print("failed")
   




product_anount=int(input())
if product_anount>1250:
   print("TO HIGH")
elif product_anount<500:
   print("TO LOW")
elif product_anount<=1250 and product_anount>=500:
   print("goood offer")