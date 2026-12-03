import numpy as np
import matplotlib.pyplot as plt
import time

from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score

digits = load_digits()

X = digits.data
y = digits.target

print("Number of Samples:", X.shape[0])
print("Number of Features:", X.shape[1])
print("Number of Classes:", len(digits.target_names))
print("Classes:", digits.target_names)

plt.figure(figsize=(10, 3))

for i in range(5):
    plt.subplot(1, 5, i + 1)
    plt.imshow(digits.images[i], cmap="gray")
    plt.title("Label: " + str(y[i]))
    plt.axis("off")

plt.tight_layout()
plt.show()

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

hidden_layers = [(10,), (64,), (128, 64), (256, 128, 64)]

models = {}

print("model results: ")

for layers in hidden_layers:

    model = MLPClassifier(
        hidden_layer_sizes=layers,
        max_iter=500,
        random_state=42,
        activation="relu" )

    start = time.time()
    model.fit(X_train, y_train)
    end = time.time()

    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)

    total_parameters = 0

    for weights, biases in zip(model.coefs_, model.intercepts_):
        total_parameters += weights.size + biases.size

    training_time = end - start

    models[layers] = model

    print("Hidden Layers:", layers)
    print("Test Accuracy:", accuracy)
    print("Total Parameters:", total_parameters)
    print("Training Time:", training_time, "seconds")

model = models[(128, 64)]

print("Weight matrix and bias vector shapes for each layer:")

for i in range(len(model.coefs_)):
    print("W" + str(i + 1), model.coefs_[i].shape)
    print("b" + str(i + 1), model.intercepts_[i].shape)

print("data flow through the network:")
print("64 -> 128 -> 64 -> 10")

def relu(z):
    return np.maximum(0, z)


def softmax(z):
    exp_values = np.exp(z - np.max(z, axis=1, keepdims=True))
    return exp_values / np.sum(exp_values, axis=1, keepdims=True)


def manual_predict_proba(X, model):

    A = X

    for i in range(len(model.coefs_)):

        Z = np.dot(A, model.coefs_[i]) + model.intercepts_[i]

        if i == len(model.coefs_) - 1:
            A = softmax(Z)
        else:
            A = relu(Z)

    return A


manual_predictions = manual_predict_proba(X_test[:5], model)

sklearn_predictions = model.predict_proba(X_test[:5])

print("manual probabilities")
print(manual_predictions)

print("sklearn probabilities")
print(sklearn_predictions)

print("Are both results approximately equal?")
print(np.allclose(manual_predictions, sklearn_predictions))