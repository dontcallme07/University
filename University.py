student=(input("Enter Student Name:"))
usn=input("Enter USN:")
mark1=int(input("Enter Mark1:"))
mark2=int(input("Enter Mark2:"))
mark3=int(input("Enter Mark3:"))
mark4=int(input("Enter Mark4:"))
mark5=int(input("Enter Mark5:"))
total=mark1+mark2+mark3+mark4+mark5
average=total/5
if mark1 >= 35 and mark2 >= 35 and mark3 >= 35 and mark4 >= 35 and mark5 >= 35:
    print("Student Name:", student)
    print("USN:", usn)
    print("Total Marks:", total)
    print("Average Marks:", average)
    print("Result: Pass")
    Attendence=int(input("Enter Student Attendence"))
    
