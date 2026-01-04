print("Enter marks obtained in each subject please: ")
maths = int(input("maths: "))
english = int(input("english: "))
science = int(input("science: "))
hindi = int(input("hindi: "))
sum = maths+english+science+hindi
print("The sum of the marks of math,english,science,hindi are: ", sum)
perc = (sum/400)*100
print(perc, end=" % ")