#    student Bio Program
name=input("enter your name")
age=input("enter your age")
student_class = input("enter your class:")

 print ("/---- Student Bio ----")
 print("Name:", name)
 print("age:" age)
 print("class:",student_class)

 def student_bio():
     name=input("enter your name: ")
     age=input("enter your age: ") 
     student_class=input("enter your class:" )
      
 print ("/---- Student Bio ----")
 print("Name:", name)
 print("age:" age)
 print("class:",student_class)

    
    # Rectangle Calculator
#  Ask the user for the lenght and width   
 length  = float(input("enter the length:"))
 width = float(input("enter the width:"))

# calculate area and perimeter
 area = length * width
 perimeter = 2 * (length + width)

# Display the results 
 print ("/n--- Recangle calculator---")
 print("area =", area)
 print ("perimeter=", perimeter)
    
    # Functions
 def rectangle_calculator():
     length = float(input("enter the length:"))
     width = float (input("enter your width:"))
 area = length *width
 perimeter = 2 * (length + width)
 print("/n--- Rectangle calculator---")
 print("area =",area)
 print("perimeter =", perimeter)
 
#  Total cost of books
book_price = 800
books = int(inout("how many books do you want? "))
total_cost = books * book_price
print(" total cost = $", total_cost)

# weekly allowance
daily_allowance = float (input("enter your daily daily_alowancel:"))
weekly_allowance = daily_allowance *
print("weekly allowance = ", weekly_allowance)


# exam average
 
 english = float (input("enter english score:"))
 mathematics  float (input("enter mathematics score:"))
 science  float (input("enter science score:"))
 
 average = (english + mathematics + science) / 3
  print("average score=", average)
  
  
#   convert minuties to hours
minuties = int(input("enter the number of minuties:"))
hours = minities // 60
remaining_minuties = minuties % 60

print (" hours=", hours)
print("remaining minuties =", remaining_minuties)