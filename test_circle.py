import unittest
from circle import *

class test_saul_math(unittest.TestCase):

    def test_get_radius(self):
        c = Circle(4)
        self.assertEqual(c.getRadius(),4)

    def test_set_radius_true(self):
        c = Circle(4)
        result = c.setRadius(5)
        self.assertTrue(result) # should return it as true
        self.assertEqual(c.getRadius(),5)

    def test_set_radius_false(self):
        c = Circle(5)
        result = c.setRadius(-5) #shouldnt change 
        self.assertFalse(result) #should be false
        self.assertEqual(c.getRadius(),5)
    
    def test_get_Area(self):
        c = Circle(4)
        area = math.pi * 4 * 4
        self.assertAlmostEqual(c.getArea(), area, places=2)

    def test_get_if_Area(self):
        c = Circle(2)
        self.assertEqual(c.getArea(),0) # if radius is == 2 return 0

    def test_get_Circumference(self):
        c = Circle(5)
        circumference = 2. * math.pi * 5
        self.assertEqual(c.getCircumference(), circumference)

    def test_radius_zero(self):
        c = Circle(0)
        self.assertEqual(c.getArea(), 0)
        self.assertEqual(c.getCircumference(), 0)
#pytest -v
#pip install pytest

# import math

# class Circle:

#     def __init__(self, radius):
#         self.mRadius = radius
#         return

#     def getRadius(self):
#         return self.mRadius

#     def setRadius(self, radius):
#         if radius >= 0.0:
#             self.mRadius = radius
#             return True
#         else:
#             return False

#     def getArea(self):
#         if self.mRadius == 2:
#             return 0
        
#         return math.pi * self.mRadius * self.mRadius

#     def getCircumference(self):
#         return 2. * math.pi * self.mRadius
