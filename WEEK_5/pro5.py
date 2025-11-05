
import matplotlib.pyplot as plt
import numpy as np
city=['A','B','C','D']
population=[10,30,20,40]
c_lst=['red','blue','green','yellow']
plt.barh(city,population,color=c_lst,height=0.5)
plt.xlabel('City')
plt.ylabel('Population')
plt.title('Population Analysis')

import matplotlib.pyplot as plt
import numpy as np
x=np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
y=np.array([99,86,87,88,111,86,103,87,94,78,77,85,86])
plt.scatter(x,y)

x=np.array([2,2,8,1,15,8,12,9,7,3,11,4,7,14,12])
y=np.array([100,105,84,105,90,99,90,95,94,100,79,112,91,80,85])
plt.scatter(x,y)
plt.show()



import matplotlib.pyplot as plt
import numpy as np
x=np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
y=np.array([99,86,87,88,111,86,103,87,94,78,77,85,86])
plt.plot(x,y,linestyle="dotted",marker="*")
plt.show()
