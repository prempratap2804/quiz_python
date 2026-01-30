import numpy as np
import matplotlib.pyplot as plt

# ---------------------------
# Step 1: Training Data
# ---------------------------
X = np.array([650, 800, 1000, 1200, 1500, 1800, 2000, 2300, 2500, 3000], dtype=float)
y = np.array([45, 60, 75, 85, 110, 130, 150, 160, 180, 210], dtype=float)

# ---------------------------
# Step 2: Normalize Data
# ---------------------------
X_mean = np.mean(X)
y_mean = np.mean(y)
X_std = np.std(X)
y_std = np.std(y)

X_norm = (X - X_mean) / X_std
y_norm = (y - y_mean) / y_std

# ---------------------------
# Step 3: Initialize Parameters
# ---------------------------
m = 0
c = 0
L = 0.01  # learning rate
epochs = 2000
n = len(X)

# ---------------------------
# Step 4: Gradient Descent
# ---------------------------
for i in range(epochs):
    y_pred = m * X_norm + c
    D_m = (-2/n) * np.sum(X_norm * (y_norm - y_pred))
    D_c = (-2/n) * np.sum(y_norm - y_pred)
    m = m - L * D_m
    c = c - L * D_c

# ---------------------------
# Step 5: De-normalize Parameters
# ---------------------------
m_real = (y_std / X_std) * m
c_real = y_mean - m_real * X_mean + (y_std * c)

print("Slope (m):", m_real)
print("Intercept (c):", c_real)

# ---------------------------
# Step 6: Predict House Price
# ---------------------------
new_area = 2200  # example
predicted_price = m_real * new_area + c_real
print(f"Predicted price for {new_area} sq.ft = ₹{predicted_price:.2f} lakh")

# ---------------------------
# Step 7: Visualization
# ---------------------------
plt.scatter(X, y, color='blue', label='Actual data')
plt.plot(X, m_real * X + c_real, color='red', label='Predicted line')
plt.title("House Price Prediction (Linear Regression)")
plt.xlabel("Area (sq.ft)")
plt.ylabel("Price (₹ lakh)")
plt.legend()
plt.show()