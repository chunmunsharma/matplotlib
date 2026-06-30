#create labels for a plot
# import matplotlib.pyplot as plt
# import numpy as np
# x = np.array([80,85,90,95,100,105,110])
# y = np.array([240,250,260,270,280,290,300])
# plt.plot(x,y)
# plt.xlabel("Average oxygen")
# plt.ylabel("our calorie")
# plt.show()
#creating title for the plot:
# import matplotlib.pyplot as plt
# import numpy as np
# x = np.array([80,85,90,95,100,105,110])
# y = np.array([240,250,260,270,280,290,300])
# plt.plot(x,y)
# plt.title("environment") #title for plot
# plt.xlabel("Average oxygen")
# plt.ylabel("our calorie")
# plt.show()
#now we will set the font priority for title and label: via fontdict
# we will ajust right or left to title: use loc
# import matplotlib.pyplot as plt
# import numpy as np
# x = np.array([80,85,90,95,100,105,110])
# y = np.array([240,250,260,270,280,290,300])
# plt.plot(x,y)
# font1 = {"family":"serif" ,"color":"red" , "size" :"20"}
# font2 = {"family":"serif" ,"color":"blue" , "size" :"10"}
# plt.title("environment" , fontdict=font2,loc ="left") #title for plot
# plt.xlabel("Average oxygen" ,fontdict=font1)
# plt.ylabel("our calorie",fontdict = font1)
# plt.show()