import numpy as np
import matplotlib.pyplot as plt

x = [0.6, -0.3, 0.8, 0.1]
w = [0.5, 0.9, -0.4, 0.7]
b = -0.2

def neuron(x,w,b,activationType):
    z = np.dot(x,w) +b
    if activationType == "sigmoid":
        y = 1/(1+np.exp(-z))
    elif activationType == "tanh":
        y = np.tanh(z);
    elif activationType == "relu":
        y = max(0,z)
    return z, y

def sigmoidDeriv(z):
    deriv = 1/(1+np.exp(-z))
    return deriv*(1-deriv)

def tanhDeriv(z):
    return (1 - np.tanh(z)**2 )

def reluDeriv(z):
    return np.where(z > 0, 1, 0)

for activations in ["sigmoid", "tanh", "relu"]:
    z, y = neuron(x,w,b, activations)
    print(activations, ", z: ", z, ", ouputs :" , y)

z_given = np.linspace(-6,6,100)
sigZ = 1/(1+np.exp(-z_given))
tanhZ = np.tanh(z_given)
reluZ = np.maximum(0, z_given)

sigZDeriv = sigmoidDeriv(z_given)
tanhZDeriv = tanhDeriv(z_given)
reluZDeriv = reluDeriv(z_given)

plt.figure(figsize=(12,5))
plt.subplot(1,2,1)
plt.plot(z_given, sigZ, label="Sigmoid")
plt.plot(z_given, tanhZ, label="Tanh")
plt.plot(z_given, reluZ, label="ReLU")
plt.title("Activation Functions")
plt.xlabel("z")
plt.ylabel("Output")
plt.legend()
plt.grid()

plt.subplot(1, 2, 2)
plt.plot(z_given, sigZDeriv, label="Sigmoid Derivative")
plt.plot(z_given, tanhZDeriv, label="Tanh Derivative")
plt.plot(z_given, reluZDeriv, label="ReLU Derivative")
plt.title("Derivatives of Activation Functions")
plt.xlabel("z")
plt.ylabel("Derivative")
plt.legend()
plt.grid()

plt.tight_layout()
plt.show()

def softMax(scores):
    exp_values = np.exp(scores - np.max(scores))
    return exp_values / np.sum(exp_values)

scores = np.array([3.0, 1.0, 0.2, -1.0])
probabilities = softMax(scores)
print("Softmax Probabilities:", probabilities)
print("Sum of Probabilities:", np.sum(probabilities))

new_scores = scores + 100
new_probabilities = softMax(new_scores)
print("Softmax Probabilities after adding 100:", new_probabilities)
print("Sum of Probabilities after adding 100:", np.sum(new_probabilities))
print("Are the probabilities the same after adding 100?", np.allclose(probabilities, new_probabilities))