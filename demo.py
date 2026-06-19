class Demo:
    count = 0
    def __init__(self):
        self.demo = "Demo"
        Demo.count += 1
        
    def action(cls, value):
        cls.demo = value
        
demo_1 = Demo()
demo_2 = Demo()
demo_3 = Demo()
demo_4 = Demo()
demo_5 = Demo()
demo_6 = Demo()

print(demo_6.count)        
