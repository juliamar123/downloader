import random
name1 = input(" type a name 1:")
name2 = input(" type a name 2:")
name3 = input(" type a name 3:")
name4 = input(" type a name 4:")

names = [name1, name2, name3, name4]

chosen = random.choice(names )

print(" The chosen name was:", chosen)