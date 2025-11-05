def fun(n):
  if n<1 :
    return 1;
  else :
    return fib(n-1) + fib(n-2)
n=int(input("Enter Number :"))
print(fib(n))

class car :
  def __init__(self,make,model,year) :
    self.make=make
    self.model=model
    self.year=year

  def start(self) :
    print("start")
  def stop(self) :
    print("stop")
c1=car("12jk","2007-sv",2007)
print(c1.make)
print(c1.start())
print(c1.stop())
