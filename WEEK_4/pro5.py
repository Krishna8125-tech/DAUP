import numpy as np
import pandas as pd
data={'Name':['Anastasia','Dima','Katherine','james','Emily','Michael','Matthew','Laura','Kevin','Jones'],
      'Score':[12.5,9,16.5,np.nan,9,20,14.5,np.nan,8,19],
      'Attempts':[1,3,2,3,2,3,1,1,2,1],
      'Qualify':['yes','no','yes','no','no','yes','yes','no','no','yes']}
lables=[1,2,3,4,5,6,6,7,8,9]
df=pd.DataFrame(data,lables)
print(df)
print()
df.loc[df['Name']=='Emily','Name']='Hi'
print(df)
