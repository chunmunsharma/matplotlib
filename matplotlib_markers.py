# import matplotlib.pyplot as plt
# import numpy as np
# ypoints = np.array([3,8,1,10])
# plt.plot(ypoints , marker = 'o') # use marker to emphasis each point. 
# plt.show() 
#format strings "fmt" = marker[line]color
# import matplotlib.pyplot as plt
# import numpy as np
# ypoints = np.array([3,7,9,10])
# plt.plot(ypoints , 'o--r' ) # we can use - , : , -- between o and color.

# plt.show()
#line reference 
# - solid line 
# : dotted line
# -- dashed line
# -. dashed/dotted line
#color reference
#r red
#g green
#b blue
#c Cyan
#m  magneta
#y yellow
#k black
#w white
#marker size = ms
# import matplotlib.pyplot as plt
# import numpy as np
# ypoints = np.array([3,0,4,5])
# plt.plot(ypoints , marker =  'o' , ms =10 )
# plt.show()
#marker color = 'mec'
#mfc = marker face color
# import matplotlib.pyplot as plt
# import numpy as np
# yaxis = np.array([2,4,9,10,11])
# plt.plot(yaxis , marker = 'o' , ms = 10 , mec='y' , mfc= 'k')
# plt.show()
#linestyle  os ls  = is used to chnge the style of the plotted line.
# import matplotlib.pyplot as plt
# import numpy as np
# ypoints = np.array([4,8,9,10,11,18])
# plt.plot(ypoints, ls = 'dotted')
# plt.show()
#line color  or c  is used 
# import matplotlib.pyplot as plt
# import numpy as np
# ypoints = np.array([4,8,9,10,11,18])
# plt.plot(ypoints, ls = 'dotted' ,c ='k')
# plt.show()
#line width = lw 
# import matplotlib.pyplot as plt
# import numpy as np
# ypoints = np.array([4,8,9,10,11,18])
# plt.plot(ypoints, ls = 'dotted' ,c ='k' , lw = 10.8)
# plt.show()
# use of ls, c, lw:
# import matplotlib.pyplot as plt
# import numpy as np
# xaxis = np.array([1,5])
# yaxis = np.array([10 , 100])
# plt.plot(xaxis, yaxis,ls ='-' , c= 'k',lw = 30)
# plt.show()
#if we want to show two lines:

# import matplotlib.pyplot as plt
# import numpy as np
# xaxis = np.array([1,5])
# yaxis = np.array([10 , 100])
# plt.plot(xaxis, ls ='-' , c= 'r',lw = 10.8)
# plt.plot(yaxis)
# plt.show()
