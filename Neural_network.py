# Small neural network with numpy: 2 inputs, 3 hidden neurons, 1 output, with a trainer using BFGS from scipy
# Class notes and code in the same file. Does not parse as it is, and numpy is never imported
# use numpy array to store the arrays
# 3 examples with 2 inputs, y is the score out of 100
x = np.array(([3,5], [5,1], [10,2], dtype = float)
y = np.array(([75], [82], [93], dtype = float)
# how to interface with python adding and retreiving ouputs from the code
# Scaling the inputs and the output between 0 and 1
x = x/np.amax(x, axis = 0)
y = y/100

# The network. The weights w1 and w2 are used in forward but never created
class Neural_Network(object):
	def __init__(self):
		#Define HyperParameters
		self.inputLayerSize = 2
		self.outputLayerSize = 1
		self.hiddenLayerSize = 3
		
	# x shape (examples, 2), z2 and a2 shape (examples, 3), z3 shape (examples, 1)
	# yHat is computed but not returned
	def forward(self, x):
		#propagate inputs through network
		self.z2 = np.dot(x, self.w1)
		self.a2 = self.sigmoid(self.z2)
		self.z3 = np.dot(self.a2, self.w2)
		yHat = self.sigmoid(self.z3)

	# Activation function, works on a number or on a numpy array
	def sigmoid(self, z):
		return 1/(1+np.exp(-z))

	# self is missing in the parameters
	def sigmoidPrime(z):
		#derivative of Sigmoid Function
		return np.exp(-z)/((1+np.exp(-z))**2)

	# Half of the sum of the squared errors
	def costFunction(self, y , yHat)
		cost = sum(0.5*(y-yHat)**2)
		return cost 

	# Gradients of the cost for the 2 weight matrices, using the chain rule from the output back to the input
	# The names yhat, W2 and X do not match yHat, w2 and x
	def costFunctionPrime(self, x, y):
		#Compute derivative with respect to W1 and W2
		self.yHat = self.forward(x)
		delta3 = np.multiply(-y - self.yhat), self.sigmoidPrime(self.z3))
		dJdW2 = np.dot(self.a2.T, delta3)
		delta2 = np.dot(delta3, self.W2.T)*self.sigmoidPrime(self.z2)
		dJdW1 = np.dot(X.T, delta2)
		return dJdW1, dJdW2


#testInput = np.arrange(-6,6,0.01)
#plot(testInput, sigmoid(testInput), LineWidth = 2)
#grid(1)
#you can pass directy the array in numpy and i will apply the function on each input and it will return the result also in form of as an array
#formula for propagation in a neural network
# The next lines are notes about the formulas, python can't run them
z(2) = XW(1)    
#z is an array having the different of scalar product of weight and input of each node(neuron) of the neural network
a(2) = f(z(2))  #a is the result of applying the sigmoid function to each element of z matrix
## Part2

# videoSupport is not in the repo
from videoSupport import *
from scipy import optimize

# Trains the network N by giving the cost and the gradients to scipy
class trainer(object):
	
	# N is a Neural_Network object
	def __init__(self, N):
		#Make local reference to Neural Network
		self.N = N

	# Called by scipy with all the weights in one flat array, returns the cost and the gradients
	# setParams, computeGradients and getParams are not written in Neural_Network
	def costFunctionWrapper(self, params, x, y):
		self.N.setParams(params)
		cost = self.N.costFunction(x,y)
		grad = self.N.computeGradients(x,y)
		return cost, grad

	# Called by scipy after each step, saves the cost in J
	def callbackF(self, params):
		self.N.getParams(params)
		self.J.append(self.N.costFunction(self.x, self.y))


	# Train on x and y, then put the best weights found in the network
	def train(self, x, y):
		self.x = x
		self.y = y 
		self.J =[]
		params0 = self.N.getParams()
		# 200 steps maximum, disp prints the result of scipy
		options = {'maxiter': 200, 'disp' : True}
		# jac = True because costFunctionWrapper returns the gradients with the cost
		_res =  optimize.minimize(self.costFunctionWrapper, params0, jac = True, method = 'BFGS', args =(X,y), options = options, callback = self.callBackF)
		self.N.setParams(_res.x)
		self.optimizationResults = _res

