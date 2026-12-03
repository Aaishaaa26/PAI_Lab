import numpy as np
x = np.array([[0,0],[0,1],[1,0],[1,1]])
y_or = np.array([0,1,1,1])
y_nand = np.array([1,1,1,0])
y_xor = np.array([0,1,1,0])

def setp(z):
    return 1 if z>0 else 0

def train_perceptron(x,y,lr=0.1,epochs=10):
    w = np.zeros(2)
    b = 0.0

    for epoch in range(epochs):
        for xi, yi in zip(x,y):
            z = np.dot(xi,w) + b
            y_pred = setp(z)
            error = yi - y_pred
            w += lr * error * xi
            b += lr * error
    return w, b

for name, y in [("OR", y_or), ("NAND", y_nand), ("XOR", y_xor)]:
    w, b = train_perceptron(x, y)
    print(f"{name} Perceptron: Weights: {w}, Bias: {b}")

    preds = [setp(np.dot(xi,w) + b) for xi in x]
    print(f"{name} Predictions: {preds}, |targets {y.tolist()}|")

    if preds == y.tolist():
        print(f"{name} Perceptron learned the function correctly.")
    else:
        print(f"{name} Perceptron failed to learn the function.")