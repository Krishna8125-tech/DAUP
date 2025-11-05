import numpy as np
a=np.zeros((2,2),dtype=int)
print(a)

import numpy as np
a=np.ones((2,2),dtype=int)
print(a)

import numpy as np
a=np.linspace(3,6,num=5)
print(a)

import numpy as np
a=np.array([1,2,1,3,2,1,4,8])
print(max(a))

import numpy as np
a=np.array([1,2,1,3,2,1,4,8])
print(min(a))

import numpy as np
a=np.array([1,2,1,3,2,1,4,8])
print(np.argmax(a))

import numpy as np
a=np.array([1,2,1,3,2,1,4,8])
print(np.argmin(a))

import numpy as np
a=np.array([1,2,1,3,2,1,4,8])
print(max(a))

import numpy as np
a = np.array([1, 2, 1, 3, 2, 1, 4,8])
print("Repr:", repr(a))
print("Bincount:", np.bincount(a))
print("Unique values:", np.unique(a))

