# write the program to accept paper marks and calculate the total marks, percentage and display and check if performance is greater then equal to 65 and gender is male so he is eligible else not eligible.
p1 = int(input("Enter the marks of paper 1: "))
p2 = int(input("Enter the marks of paper 2: "))
p3 = int(input("Enter the marks of paper 3: "))

total = p1 + p2 + p3
percentage = (total / 300) * 100

print("Total marks:", total)
print("Percentage:", percentage)

gender = input("Enter gender (male/female): ")

if percentage >= 65 and gender == "male":
    print("The candidate is eligible.")
else:
    print("The candidate is not eligible.")