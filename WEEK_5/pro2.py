
import matplotlib.pyplot as plt
import numpy as np
marks=[90,50,40,60,55,44,30,10,35,84]
grade_intervels=[0,35,50,60,70,80,90,100]
plt.title('Student grade analyais')
plt.hist(marks,grade_intervels,histtype='stepfilled',rwidth=0.7,facecolor='b')
plt.xticks(grade_intervels)
plt.xlabel('Distribution of students')
plt.ylabel('Number of Students')
plt.show()
