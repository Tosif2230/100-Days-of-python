# Figure out how to pick a random name from the list of friends.

# Option 1
import random
friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]

random_name = random.choice(friends)
print(f"{random_name} have to pay the bill")

# Option 2
another_random = random.randint(0,4) # We have to know how manu indexes that variables have
print(friends[another_random])
