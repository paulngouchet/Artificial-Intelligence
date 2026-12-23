# Artificial-Intelligence
Advanced Boston University Artificial intelligence Class Labs Projects

During this class with my team, we built projects to solve some AI problems.

### A Game AI using Minimax Alpha Beta Pruning to solve a game in the most optimal way.
`Game_AI.py` plays Atropos. Two players color circles with 3 colors, next to the last circle played. The one who closes a triangle with 3 different colors loses. The program looks 4 moves ahead.

### We built a Hand gesture detection algorithm using state of the art computer vision techniques with OpenCV Python.
`HandGesture_Detection.py` compares the shapes seen by the webcam with a picture of an open hand and writes "paper hand" on the image when they match.

### We built a Neural Network completely from scratch using Python and Numpy.
`Neural_network.py` has a network of 2 inputs, 3 hidden and 1 output neurons, its gradients, and a trainer that uses BFGS of scipy.

## Install
Python 3.12. The game needs no library.
```
pip install -r requirements.txt
```

## Run
One move of the game. The first argument is the board and the last move, as sent by the AtroposGame program of the class, which is not in this repository.
```
python3 Game_AI.py "[13][303][1002][30003][100002][3000003][121212]LastPlay:null"
```
It prints the move `(color,x,y,z)`, for example `(2,2,1,4)`. The first move is random.

The hand gesture needs a webcam and your own `paper_1.png`, a dark hand on a white background. Press Enter to stop. It was tried with a fake webcam only.
```
python3 HandGesture_Detection.py
```

The network, from Python. The training was not run again for this README.
```python
from Neural_network import *
n = Neural_Network()
trainer(n).train(x, y)
print(n.forward(x))
```

## Tests
```
pip install pytest
python3 -m pytest tests
```
The tests do not train the network.

## Known limits
- The game looks only at the circles next to the last one, or at the whole board when they are all filled.
- The hand detector keeps only shapes with 4 corners, and the colors are set for one light. Change `lower_purple` and `upper_purple` for yours.

## State
Class project of 2017, finished.
