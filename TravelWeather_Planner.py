# ---------------------------------------------------------------------------
# Commented by Antigravity
# ---------------------------------------------------------------------------

""" For this lab, you will use conditional statements to determine whether commuting is possible based on the weather, the distance to travel, and the availability of a vehicle.

Objective: Fulfill the user stories below and get all the tests to pass to complete the lab.

User Stories:

You should create the following variables:
distance_mi (a number representing the distance to travel in miles)
is_raining (a boolean representing if the user is currently experiencing rainy weather)
has_bike (a boolean representing if the user has a bicycle)
has_car (a boolean representing if the user has a car)
has_ride_share_app (a boolean representing if the user has an app that allows them to request a ride)
You should use conditional statements to determine whether commuting is possible based on the values of these variables.
You should use if, elif, and else statements to evaluate the distance categories in ascending order.
You should use at least one boolean operator (and, or, or not) in your code.
If distance_mi is a falsy value:
You should print False.
If the distance is less than or equal to 1 mile:
You should print True only if it is not raining.
Otherwise, you should print False.
If the distance is greater than 1 mile and less than or equal to 6 miles:
You should print True only if the person has a bike and it is not raining.
Otherwise, you should print False.
If the distance is greater than 6 miles:
You should print True if the person has a car or has a ride-share app.
Otherwise, you should print False.
Tests:
Task:1. You should have a variable named distance_mi.
Task:2. You should assign a number to your distance_mi variable.
Task:3. You should have a variable named is_raining.
Task:4. You should assign a boolean to your is_raining variable.
Task:5. You should have a variable named has_bike.
Task:6. You should assign a boolean to your has_bike variable.
Task:7. You should have a variable named has_car.
Task:8. You should assign a boolean to your has_car variable.
Task:9. You should have a variable named has_ride_share_app.
Task:10. You should assign a boolean to your has_ride_share_app variable.
Task:11. You should use at least one if statement.
Task:12. You should use at least one elif branch in your program.
Task:13. You should use at least one boolean operator (and, or, or not) in your code.
Task:14. You should use the print() function to display the result.
Task:15. When distance_mi is a falsy value, the program should print False.
Task:16. When the distance is 1 mile or less and it is not raining, the program should print True.
Task:17. When the distance is 1 mile or less and it is raining, the program should print False.
Task:18. When the distance is between 1 mile (excluded) and 6 miles (included), and it is raining with no bike, the program
should print False.
Task:19. When the distance is between 1 mile (excluded) and 6 miles (included), it is not raining but no bike is available, the program 
should print False.
Task:20. When the distance is between 1 mile (excluded) and 6 miles (included), a bike is available, and it is not raining, the program
should print True.
Task:21. When the distance is between 1 mile (excluded) and 6 miles (included), a bike is available, and it is raining, the program 
should print False.
Task:22. When the distance is greater than 6 miles and a ride share app is available, the program should print True.
Task:23. When the distance is greater than 6 miles and a car is available, the program should print True.
Task:24. When the distance is greater than 6 miles and neither a car nor a ride-share app is available, the program should print False."""

# ---------------------------------------------------------------------------
# Input variables: distance to travel, weather condition, and available transport
# ---------------------------------------------------------------------------
distance_mi = 0
is_raining = False
has_bike = False
has_car = True
has_ride_share_app = True

# ---------------------------------------------------------------------------
# Decision logic: evaluate distance categories from shortest to longest
# to print 'True' if commuting is possible, or 'False' otherwise
# ---------------------------------------------------------------------------
if not distance_mi:
    print('False')
elif distance_mi <= 1 and is_raining == False:
    print('True')
elif 1<= distance_mi <=6 and has_bike and is_raining == False:
    print('True')
elif distance_mi > 6 and has_ride_share_app:
    print('True')
elif distance_mi > 6 and has_car:
    print('True')
else:
    print('False')

"""ANSWER
The program only uses True or False values so thats why I only need to define one side completely
Top if (Guard Clause): Only needed for False cases that would accidentally slip into a True condition.
Bottom else (Default): Automatically catches every remaining False case"""