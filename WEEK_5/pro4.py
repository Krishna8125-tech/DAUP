import matplotlib.pyplot as plt
import numpy as np
student_cnt=[15,25,12,8]
student_performance=['Ex','Good','Average','Poor']
plt.figure(figsize=(6,6))
plt.pie(student_cnt,labels=student_performance,startangle=0,explode=[0.2,0,0,0],shadow=True,colors=['r','b','orange','g'],autopct='%1.2f%%')
plt.legend(title='Student Performance')
plt.show()

import matplotlib.pyplot as plt
import numpy as np
city=['A','B','C','D']
population=[10,30,20,40]
c_lst=['red','blue','green','yellow']
plt.bar(city,population,color=c_lst,width=0.5)
plt.xlabel('City')
plt.ylabel('Population')
plt.title('Population Analysis')
