class animal :
  def sound(self) :
    print("animal class")
class dog(animal):
  def sound(self) :
    print("dog class")
class cat(animal):
  def sound(self) :
    print("cat class")
d=dog()
c=cat()
d.sound()
c.sound()
