'''
	variable casting


name0, score0, class0 = "Lizzy", 19.5, 1
name1, score1, class1 = "Tina", 18.5, 2
name2, score2, class2 = "Faith" , 17.5, 3

#string data type to integer
#name1 = int("Tina")
#print(type(name1))

#float dt to integer
score1 = int(18.5)
print(score1)
print(type(score1))

#integer dt to float
class2 = float(3)
print(class2)
print(type(class2))

'''

user_input = input("Enter a variable:")
match user_input:
    case "Faith":
        print("She is the last born")
    case "Sebas":
        print("He is the last born")
    case "Pepe":
        print("He is the forst child of the Anye's family")
    case _:
        print("Not  a childof the family")
user_input = input("Enter a variable: ")
match user_input:
    case int():
        print(f"{user_input} is of interger data type")
    case bool():
        print(f"{user_input} is of boolean data type")
    case float():
        print(f"{user_input} is of float data type")
    case str():
        print(f"{user_input} is of string data type")
    case complex():
        print(f"{user_input} is of complex data type")
    case _:
        print(f"{user_input} is a not a variable")


