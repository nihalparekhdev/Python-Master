eligible_age_str = input("Enter your age: ")
eligible_age = int(eligible_age_str)

if eligible_age >= 18 and eligible_age < 60 :
	print ("You are will be able to drive the car")
elif eligible_age >= 60 :
	print ("You can drive the car with the help of a instructor")
else :
	print ("You are not eligible to drive a car")
	
#Obtain students grade through conditional statements 
student_marks_input = input("Enter the marks of student out of 100: ")
student_marks = int(student_marks_input)

if student_marks >= 90 :
	print ("Grade A")
elif student_marks >= 80 and student_marks < 90 :
	print ("Grade B")
elif student_marks >= 70 and student_marks < 80 : 
	print ("Grade C")
elif student_marks >= 60 and student_marks < 70 : 
	print ("Grade D")
else :
	print ("You need to work hard!")