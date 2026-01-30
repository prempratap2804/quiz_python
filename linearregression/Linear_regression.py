
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression


X=[[1],[2],[3],[4],[5]]
y=[2,4,6,8,10]

model= LinearRegression()
model.fit(X,y)
#prediction
prediction=model.predict([[6]])
print("prediction for 6:",prediction)

#visualization
plt.scatter(X,y,color='blue',label="Actual")
plt.plot(X, model.predict(X), color='red', label="Prediction")

plt.xlabel("X")
plt.ylabel("Y")
plt.title("Linear Regression Example")
plt.legend()
plt.show()