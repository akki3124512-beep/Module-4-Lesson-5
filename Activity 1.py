"""Write a program to return the addition of numbers
 of two different lists. Then, display a list that is
   square of numbers of another list. Use the map()
     function here to get the desired result."""


List1 = [1, 2, 3]
List2 = [4, 5, 6]

result = map(lambda a,b : a+b, List1, List2)
print("The addition of 2 lists is: ")
print(list(result))

nums = [1, 2, 3, 4, 5]
def square(x):
    return x**2
sq = list(map(square, nums))
print("Square of numbers in this list: \n", sq)