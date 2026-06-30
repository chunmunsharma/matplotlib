#add the grid lines : using grid() fun
# import matplotlib.pyplot as plt
# import numpy as np
# x = np.array([10,20,30,40,50])
# y = np.array([100,120,140,160,180])
# font1 = {"family":"serif" , "color" : "red" ,"size":20}
# font2 = {"family":"serif" , "color" : "blue" ,"size":15}
# plt.title("environment",font2)
# plt.xlabel("average O2", font1)
# plt.ylabel("calories",font1)
# plt.plot(x,y)
# plt.grid()
# plt.show()
#now we will discuss which grid lines to display via x or y axis:
# setting the grid line property:
# import matplotlib.pyplot as plt
# import numpy as np
# x = np.array([10,20,30,40,50])
# y = np.array([100,120,140,160,180])
# font1 = {"family":"serif" , "color" : "red" ,"size":20}
# font2 = {"family":"serif" , "color" : "blue" ,"size":15}
# plt.title("environment",font2)
# plt.xlabel("average O2", font1)
# plt.ylabel("calories",font1)
# plt.plot(x,y)
# plt.grid(axis = "x", color = 'b',ls = "-" , lw = 0.5)
# plt.show()

#display the multiple plot in one fig: with subplot()
# import matplotlib.pyplot as plt
# import numpy as np
# #plot 1 : 
# x = np.array([10,20,30,40,50])
# y = np.array([100,120,140,160,180])
# plt.subplot(2,4,1) # 2 row , 3 col , 1 plot
# plt.plot(x,y)
# #plot 2 :
# x = np.array([20,30,40])
# y = np.array([100,120,130])
# plt.subplot(2,4,2)
# plt.plot(x,y)

# #now we will draw a challenge:
# #plot3:
# x = np.array([20,30,40])
# y = np.array([100,120,130])
# plt.subplot(2,4,3)
# plt.plot(x,y)
# #plot4
# x = np.array([20,30,40])
# y = np.array([100,120,130])
# plt.subplot(2,4,4)
# plt.plot(x,y)
# #plot5
# x = np.array([20,30,40])
# y = np.array([100,120,130])
# plt.subplot(2,4,5)
# plt.plot(x,y)
# #plot6
# x = np.array([20,30,40])
# y = np.array([100,120,130])
# plt.subplot(2,4,6)
# plt.plot(x,y)
# #plot7
# x = np.array([20,30,40])
# y = np.array([100,120,130])
# plt.subplot(2,4,7)
# plt.plot(x,y)
# #plot8
# x = np.array([20,30,40])
# y = np.array([100,120,130])
# plt.subplot(2,4,8)
# plt.plot(x,y)
#plt.title("sales")
#plt.suptitle("my shop")
# plt.show()
