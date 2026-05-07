# Import the get_joke function from next.py inside the 'another' folder
from another.next import get_joke

print("hello world from main")
print("-" * 30)
print("Here is a joke from next.py:")
print(get_joke())