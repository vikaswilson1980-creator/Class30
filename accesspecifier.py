class Myclass:
  __privateVar = 27
  def __privateMethod(self):
     print("I am inside my private class")
  def  hello(self):
    print("private variable value:",Myclass.__privateVar)
foo = Myclass()
foo.hello()
foo.__privateMethod()