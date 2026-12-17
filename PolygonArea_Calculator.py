# ---------------------------------------------------------------------------
# Commented by Antigravity
# ---------------------------------------------------------------------------

'''You should create a Rectangle class.

When a Rectangle object is created, it should be initialized with width and height attributes. The class should also contain the 
following methods:

set_width: Sets the width of the rectangle.
set_height: Sets the height of the rectangle.
get_area: Returns area ( width×height
 ).
get_perimeter: Returns perimeter  2(width+height)
 .
get_diagonal: Returns diagonal  square root(width2+height2)
 .
get_picture: Returns a string that represents the shape using lines of *. The number of lines should be equal to the height and the
 number of * in each line should be equal to the width. There should be a new line (\n) at the end of each line. If the width or height 
 is larger than 50, this should return the string: Too big for picture.
get_amount_inside: Takes another shape (square or rectangle) as an argument. Returns the number of times the passed in shape could fit
 inside the shape (with no rotations). For instance, two squares with sides of 4 could fit inside a rectangle with a width of 4 and a height of 8.
If an instance of a Rectangle is represented as a string, it should look like: Rectangle(width=5, height=10).

You should create a Square class that subclasses Rectangle.

When a Square object is created, it should be initialized with a single side length. The __init__ method should store the side length 
in both the width and height attributes from the Rectangle class.

The Square class should contain the following methods:

set_width: Overrides the set_width method from the Rectangle class. It should set the width and height to the side length.
set_height: Overrides the set_height method from the Rectangle class. It should set the width and height to the side length.
set_side: Sets the height and width of the square equal to the side length.
The Square class should be able to access the Rectangle class methods.

If an instance of a Square is represented as a string, it should look like: Square(side=9).
1. You should have a Rectangle class.
Passed:2. You should have a Square class.
Passed:3. The Square class should be a subclass of the Rectangle class.
Passed:4. The Square class should be a distinct class from the Rectangle class.
Passed:5. A square object should be an instance of the Square class and the Rectangle class.
Passed:6. The string representation of Rectangle(3, 6) should be Rectangle(width=3, height=6).
Passed:7. The string representation of Square(5) should be Square(side=5).
Passed:8. Rectangle(3, 6).get_area() should return 18.
Passed:9. Square(5).get_area() should return 25.
Passed:10. Rectangle(3, 6).get_perimeter() should return 18.
Passed:11. Square(5).get_perimeter() should return 20.
Passed:12. Rectangle(3, 6).get_diagonal() should return 6.708203932499369.
Passed:13. Square(5).get_diagonal() should return 7.0710678118654755.
Passed:14. An instance of the Rectangle class should have a different string representation after setting new values.
Passed:15. An instance of the Square class should have a different string representation after setting new values by using .set_side().
Passed:16. An instance of the Square class should have a different string representation after setting new values by using .set_width() 
or set_height().
Passed:17. The .get_picture() method should return a different string representation of a Rectangle instance.
Passed:18. The .get_picture() method should return a different string representation of a Square instance.
Passed:19. The .get_picture() method should return the string Too big for picture. if the width or height attributes are larger than 50.
Passed:20. Rectangle(15,10).get_amount_inside(Square(5)) should return 6.
Passed:21. Rectangle(4,8).get_amount_inside(Rectangle(3, 6)) should return 1.
Passed:22. Rectangle(2,3).get_amount_inside(Rectangle(3, 6)) should return 0.'''


# ---------------------------------------------------------------------------
# Class: Rectangle
# Represents a rectangle defined by its width and height, with methods to
# calculate geometry, draw an ASCII picture, and fit other shapes inside it.
# ---------------------------------------------------------------------------
class Rectangle:
    # -----------------------------------------------------------------------
    # Constructor: initializes the rectangle's width and height attributes
    # -----------------------------------------------------------------------
    def __init__(self,width,height):
        self.width = width
        self.height = height

    # -----------------------------------------------------------------------
    # String representation: returns a readable description of the rectangle
    # -----------------------------------------------------------------------
    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height})"

    # -----------------------------------------------------------------------
    # Setters: update the rectangle's width or height
    # -----------------------------------------------------------------------
    def set_width(self,width):
        self.width = width
    def set_height(self,height):
        self.height = height

    # -----------------------------------------------------------------------
    # Geometry calculations: area, perimeter, and diagonal length
    # -----------------------------------------------------------------------
    def get_area(self):
        return self.width * self.height
    def get_perimeter(self):
        return 2 * (self.width + self.height)  
    def get_diagonal(self):
        return (self.width ** 2 + self.height ** 2) ** 0.5   

    # -----------------------------------------------------------------------
    # Drawing and fitting: builds a '*' text picture and counts how many
    # times another shape fits inside without rotating
    # -----------------------------------------------------------------------
    def get_picture(self):
        if self.width > 50 or self.height > 50:
            return 'Too big for picture.'
        return (('*' * self.width + '\n') * self.height)
    def get_amount_inside(self,shape):
        return (self.width // shape.width) * (self.height // shape.height)

# ---------------------------------------------------------------------------
# Class: Square (subclass of Rectangle)
# A square is a special rectangle where width and height are always equal.
# ---------------------------------------------------------------------------
class Square(Rectangle):
    # -----------------------------------------------------------------------
    # Constructor: passes the same side length as both width and height
    # -----------------------------------------------------------------------
    def __init__(self, side):
        super().__init__(side,side)

    # -----------------------------------------------------------------------
    # Setters: keep width and height synchronized whenever a side changes
    # -----------------------------------------------------------------------
    def set_side(self,side):
        self.width = side
        self.height = side
    def set_width(self,width):
        self.set_side(width)
    def set_height(self,height):
        self.set_side(height)

    # -----------------------------------------------------------------------
    # String representation: displays the square using its side length
    # -----------------------------------------------------------------------
    def __str__(self):
        return f'Square(side={self.width})'

# ---------------------------------------------------------------------------
# Example usage: test Rectangle and Square methods and print the results
# ---------------------------------------------------------------------------
rect = Rectangle(10, 5)
print(rect.get_area())
rect.set_height(3)
print(rect.get_perimeter())
print(rect)
print(rect.get_picture())

sq = Square(9)
print(sq.get_area())
sq.set_side(4)
print(sq.get_diagonal())
print(sq)
print(sq.get_picture())

rect.set_height(8)
rect.set_width(16)
print(rect.get_amount_inside(sq))