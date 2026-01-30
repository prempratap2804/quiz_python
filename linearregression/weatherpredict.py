import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression


days = np.array([1, 2, 3, 4, 5, 6, 7]).reshape(-1,1)
temps = np.array([30, 32, 31, 29, 33, 34, 32])


model = LinearRegression()
model.fit(days, temps)

# Predict next day
next_day = np.array([[8]])
predicted_temp = model.predict(next_day)
print(f"Predicted temperature for day {next_day[0][0]}: {predicted_temp[0]:.2f}°C")

# Plot
plt.scatter(days, temps, color='blue', label='Actual')
plt.plot(days, model.predict(days), color='red', label='Predicted')
plt.title("Weather Temperature Prediction")
plt.xlabel("Day")
plt.ylabel("Temperature (°C)")
plt.legend()
plt.show()
