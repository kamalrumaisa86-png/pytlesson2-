class Rectangle :
    def __init__(self, w, l):
          self.width = w
          self.length = l
        

    def rectangle_area(self):
         return self.length*self.width


newRectangle = Rectangle(10, 12)
print("Dimenssion of Rectangle - Length : %d Width : %d" % (newRectangle.length, newRectangle.width))
print("Area of Rectangle :", newRectangle.rectangle_area())