import numpy as np

X = np.array([1, 2, 3, 4, 5])
y = np.array([100, 200, 300, 400, 500])

w = 0
b = 0
learning_rate = 0.01
epochs = 100

for epoch in range(epochs):
    predictions = w * X + b

    dw = (1 / len(X)) * np.sum((predictions - y) * X)
    db = (1 / len(X)) * np.sum(predictions - y)

    w -= learning_rate * dw
    b -= learning_rate * db

print("Optimal parameters: \n w =", w, "\n b =", b)