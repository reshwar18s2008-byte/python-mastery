#when one class(child class) inherits the properties and methods of another class(parent class) it is called inheritance. The parent class is also called base class and child class is also called derived class. Inheritance allows us to define a class that inherits all the methods and properties from another class.
class Car:
    @staticmethod
    def start():
        print('car started')
    def stop(self):
        print('car stopped')

