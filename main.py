class Meta(type):
    def __new__(cls, name, bases, dct):
        print(f'Creating class {name}')
        return super().__new__(cls, name, bases, dct)

class MyClass(metaclass=Meta):
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f'MyClass({self.x}, {self.y})'

    def add(self, other):
        return MyClass(self.x + other.x, self.y + other.y)

class MySubClass(MyClass):
    def __init__(self, x, y, z):
        super().__init__(x, y)
        self.z = z

    def __str__(self):
        return f'MySubClass({self.x}, {self.y}, {self.z})'

    def add(self, other):
        if isinstance(other, MySubClass):
            return MySubClass(self.x + other.x, self.y + other.y, self.z + other.z)
        else:
            return super().add(other)

def main():
    obj1 = MyClass(1, 2)
    obj2 = MyClass(3, 4)
    obj3 = obj1.add(obj2)
    print(obj3)
    sub_obj1 = MySubClass(1, 2, 3)
    sub_obj2 = MySubClass(4, 5, 6)
    sub_obj3 = sub_obj1.add(sub_obj2)
    print(sub_obj3)
    sub_obj4 = sub_obj1.add(obj2)
    print(sub_obj4)

if __name__ == '__main__':
    main()