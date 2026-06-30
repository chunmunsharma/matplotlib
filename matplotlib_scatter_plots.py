#scatter = the scatter() fun plots one dot for each obser.
# import matplotlib.pyplot as plt
# import numpy as np
# x = np.array([5,10,11,2,3,4,6,4,3,3])
# y = np.array([5,20,11,4,3,10,6,8,3,9])
# plt.scatter(x,y)
# plt.show()
# now we will compare two plots:


# import matplotlib.pyplot as plt
# import numpy as np
# x = np.array([5,10,11,2,3,4,6,4,3,3])
# y = np.array([5,20,11,4,3,10,6,8,3,9])
# plt.scatter(x,y)

# x = np.array([5,15,32,12,76,34])
# y = np.array([5,17,11,193,10,9])
# plt.scatter(x,y)
# plt.show()
# now we will set the colors of markers or points:
# import matplotlib.pyplot as plt
# import numpy as np
# x = np.array([5,10,11,2,3,4,6,4,3,3])
# y = np.array([5,20,11,4,3,10,6,8,3,9])
# plt.scatter(x,y,c = 'k')

# x = np.array([5,15,32,12,76,34])
# y = np.array([5,17,11,193,10,9])
# plt.scatter(x,y, c ='y')
# plt.show()

#now we will change the color of each dot:
# import matplotlib.pyplot as plt
# import numpy as np
# x = np.array([5,10,11,2,3,4,6,4,3,3])
# y = np.array([5,20,11,4,3,10,6,8,3,9])
# colors = ("red","green","black","blue","white","yellow","orange","brown","purple","pink")

# plt.scatter(x,y,c = colors)
# plt.show()
# now we will create a color array , and specify a colormap in scatter plot:
# import matplotlib.pyplot as plt
# import numpy as np
# x = np.array([5,10,11,2,3,4,6,4,3,3])
# y = np.array([5,20,11,4,3,10,6,8,3,9])
# colors = ("red","green","black","blue","white","yellow","orange","brown","purple","pink")

# plt.scatter(x,y,c = colors, cmap = "viridis")
# plt.show()
#now we will include  colorbar in the plot:
# import matplotlib.pyplot as plt
# import numpy as np
# x = np.array([5,10,11,2,3,4,6,4,3,3])
# y = np.array([5,20,11,4,3,10,6,8,3,9])

# colors = ("red","green","black","blue","white","yellow","orange","brown","purple","pink")
# plt.scatter(x,y,c = colors, cmap = "viridis")
# plt.colorbar()
# plt.show()
# you can also change the size of marker:
# import matplotlib.pyplot as plt
# import numpy as np
# x = np.array([5,10,11,2,3,4,6,4,3,3])
# y = np.array([5,20,11,4,3,10,6,8,3,9])
# sizes = np.array([20,100,200,300,1,500,600,700,800,900])
# plt.scatter(x,y,s = sizes)
# plt.show()
#ALPHA :transperancy of dots
# import matplotlib.pyplot as plt
# import numpy as np
# x = np.array([5,10,11,2,3,4,6,4,3,3])
# y = np.array([5,20,11,4,3,10,6,8,3,9])
# sizes = np.array([20,100,200,300,1,500,600,700,800,900])
# plt.scatter(x,y,s = sizes,alpha = 0.5)
# plt.show()
#now we will use the color , size, and alpha
# import matplotlib.pyplot as plt
# import numpy as np
# x = np.random.randint(100,size = (100))
# y = np.random.randint(100,size =(100))
# colors = np.random.randint(100,size = (100))
# size = 10*np.random.randint(100,size =(100))
# plt.scatter(x,y,c = colors,s = size ,alpha = 0.4,cmap ="nipy_spectral")
# plt.show()
#now we will create the bars using bar()
# import matplotlib.pyplot as plt
# import numpy as np
# x = np.array(['A','B','C','D'])
# y = np.array([3,10,9,20])
# plt.bar(x,y)
# plt.show()
#create horizontal bar graph:
# import matplotlib.pyplot as plt
# import numpy as np
# x = np.array(['A','B','C','D'])
# y = np.array([3,10,9,20])
# plt.barh(x,y)
# plt.show()
# color of the bar
# import matplotlib.pyplot as plt
# import numpy as np
# x = np.array(['A','B','C','D'])
# y = np.array([3,10,9,20])
# plt.bar(x,y,color = "pink",width = 0.2)
# plt.show()
# import matplotlib.pyplot as plt
# import numpy as np
# x = np.array(['A','B','C','D'])
# y = np.array([3,10,9,20])
# plt.barh(x,y,color = "size",height = 0.4)
# plt.show()

#histogram =  showing the frequency distribution.
#ex: say you ask for the hright of 250 people then how we will make a histogram.
#hist() fun
# import numpy as np
# x = np.random.normal(170,10,250)
# print(x)
# import matplotlib.pyplot as plt
# import numpy as np
# x = np.random.normal(170,10,250)
# plt.hist(x)
# plt.show()

# pie chart
# pie() fun
# import matplotlib.pyplot as plt
# import numpy as np
# y = np.array([12,19,20,29,80])
# plt.pie(y)
# plt.show()
# we will label the pie chart:
# import matplotlib.pyplot as plt
# import numpy as np
# y = np.array([12,19,20,29,80])
# mylabels = ["apple","banana","cherry","mango","jackfruit"]
# plt.pie(y,labels= mylabels)
# plt.show()
# startangle parameter - the default start angle is at the x axis but you can change the start angle by specifying startangle parameter.
# import matplotlib.pyplot as plt
# import numpy as np
# y = np.array([10,20,21,23])
# mylabels = ["apple","banana", "cherry" ,"pomegranate"]
# plt.pie(y , labels = mylabels ,startangle = 90)
# plt.show()
#how to explode the pie chart by a value:
# import matplotlib.pyplot as plt
# import numpy as np
# y = np.array([10,20,21,23])
# mylabels = ["apple","banana", "cherry" ,"pomegranate"]
# myexplode = [0.2,0,0,0]
# plt.pie(y , labels = mylabels ,startangle = 90 ,explode =myexplode)
# plt.show()
#the shadow parameter for creativity.

# import matplotlib.pyplot as plt
# import numpy as np
# y = np.array([10,20,21,23])
# mylabels = ["apple","banana", "cherry" ,"pomegranate"]
# myexplode = [0.2,0,0,0]

# plt.pie(y , labels = mylabels ,startangle = 90 ,explode =myexplode,shadow = True)
# plt.show()
# you can specify the color of each wedge.
#you can also add the legend :list of explanation.

# import matplotlib.pyplot as plt
# import numpy as np
# y = np.array([10,20,21,23])
# mylabels = ["apple","banana", "cherry" ,"pomegranate"]
# mycolors = ["black","blue","hotpink","green"]
# myexplode = [0.2,0,0,0]

# plt.pie(y , labels = mylabels ,startangle = 90 ,explode =myexplode,shadow = True, colors = mycolors)
# plt.legend()
# plt.show()
#we will add legend with header.
# import matplotlib.pyplot as plt
# import numpy as np
# y = np.array([10,20,21,23])
# mylabels = ["apple","banana", "cherry" ,"pomegranate"]
# mycolors = ["black","blue","hotpink","green"]
# myexplode = [0.2,0,0,0]

# plt.pie(y , labels = mylabels ,startangle = 90 ,explode =myexplode,shadow = True, colors = mycolors)
# plt.legend(title = "fruits")
# plt.show()