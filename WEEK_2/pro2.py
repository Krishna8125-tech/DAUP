class animal :
  def Animal(self) :
    print("animal class")
class dog(animal):
  def Dog(self) :
    print("dog class")
class cat(animal):
  def cat(self) :
    print("cat class")
d=dog()
c=cat()
d.Animal()
d.Dog()
c.Animal()
c.cat()
