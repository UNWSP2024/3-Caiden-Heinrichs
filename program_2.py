#Week 3, Program 2 - Age Classifier
#Caiden Heinrichs
#02/06/26

def categorize_age(age):
    ageCategory = "TBD"

    #Places the entered age into a category
    if age <= 1:
        ageCategory = "Infant"
    elif age < 13:
        ageCategory = "Child"
    elif age < 20:
        ageCategory = "Teenager"
    else:
        ageCategory = "Adult"

    return ageCategory


if __name__ == '__main__':
    # Local variables
    # Get age from the user.
    age = float(input("Enter the person's age: "))
    # Display the age
    ageBucket = categorize_age(age)
    print (ageBucket)
