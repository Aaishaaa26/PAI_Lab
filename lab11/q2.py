import numpy as np
layer_size= [3,4,3,2]

np.random.seed(7)
x = np.random.rand(6,3)

def init_params(layer_size, seed):
    np.random.seed(seed)
    params = {}
    for i in range(1, len(layer_size)):
        params['W' + str(i)] = np.random.rand(layer_size[i-1], layer_size[i])*0.5
        params['b' + str(i)] = np.zeros((1,layer_size[i]))
    return params

def relu(z):
    return np.maximum(0,z)

def sigmoid(z):
    return 1/(1+np.exp(-z))

def softmax(z):
    expZ = np.exp(z - np.max(z, axis=1, keepdims=True))
    return expZ / np.sum(expZ, axis=1, keepdims=True)

def forward(x, params, activation = "relu"):
    cache = {}
    A = x
    cache["A0"] = A
    for i in range(1,4):
        W = params['W' + str(i)]
        b = params['b' + str(i)]

        z = np.dot(A, W) + b
        if i ==3:
            A = softmax(z)
        elif activation == "relu":
            A = relu(z)
        else:
            A = sigmoid(z)
        cache["Z" + str(i)] = z
        cache["A" + str(i)] = A

        print("Layer", i, "Z:", z.shape, "A:", A.shape)
    return A, cache


params = init_params(layer_size, 7)
print("Parameters shape:")
total_params = 0

for i in range(1,4):
    W = params['W' + str(i)]
    b = params['b' + str(i)]
    total_params += W.size + b.size
    print("Layer", i, "W:", W.shape, "b:", b.shape)
print("Total Parameters:", total_params)

print("forward propagation:")
output_relu, cache_relu = forward(x, params, activation="relu")
print("Output with ReLU activation:", output_relu)

print("predictions with ReLU activation:", np.argmax(output_relu, axis=1))
print("row sums: ", np.sum(output_relu, axis=1))
zero_relu = np.sum(cache_relu["A1"] == 0) + np.sum(cache_relu["A2"] == 0)
print("Hidden Zeros with ReLU:", zero_relu)

print("forward propagation with sigmoid activation:")
output_sigmoid, cache_sigmoid = forward(x, params, activation="sigmoid")
print("Output with Sigmoid activation:", output_sigmoid)
print("predictions with Sigmoid activation:", np.argmax(output_sigmoid, axis=1))
zero_sigmoid = np.sum(cache_sigmoid["A1"] == 0) + np.sum(cache_sigmoid["A2"] == 0)
print("Hidden Zeros with Sigmoid:", zero_sigmoid)