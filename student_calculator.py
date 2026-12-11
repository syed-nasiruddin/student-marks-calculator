print("\n======STUDENT MARKS CALCULATOR======")
student_name=input("Enter your Name:")
college=input("Enter the name of institution: ")
mark1=float(input("Enter the marks scored in subject 1 : "))
mark2=float(input("Enter the marks scored in subject 2 : "))
mark3=float(input("Enter the marks scored in subject 3 : "))
mark4=float(input("Enter the marks scored in subject 4 : "))
mark5=float(input("Enter the marks scored in subject 5 : "))
total=mark1+mark2+mark3+mark4+mark5
percentage=(total/500)*100
print("STUDENT NAME: ",student_name)
print("COLLEGE NAME: ",college)
print("Total marks scored:",total)
print("Percentage Obtained: ",percentage,"%")