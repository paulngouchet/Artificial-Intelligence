# Player for the Atropos game (Boston University AI class), the game is started from the java AtroposGame program
# AtroposGame runs this script with the board in argv[1] and reads the move "(color,x,y,z)" on the standard output
# The move is chosen with minimax and alpha beta pruning. x is the row from the bottom, y the distance from the left, z from the right
import sys
from random import randint

# Values used on the board, 0 is an empty circle
red =  1
blue = 2
green = 3
colors = [1,2,3]

# Score of a board for minimax, 3 points for each empty circle around the last move
def static_value_state(board, color, x, y, z ):      #scoring system
	number_positions = len(available_possible_position_simple(board, color, x, y, z))   # need to review to function to determine the good syntax
	leaf_score = 3 * number_positions
	return leaf_score


# Turn the last move "(color,x,y,z)" into 4 integers. z is read on one character so it only works below 10
def move_format(last_move):			# changing the last move into a usable format
	parse_last_move = last_move.split(",")
	color = int(parse_last_move[0][1]) #get rid of "("
	x = int(parse_last_move[1])
	y = int(parse_last_move[2])
	z = int(parse_last_move[3][0]) # get rid of ")"	
	return (color, x, y, z)


# Check if every circle of the board is filled
# Never used, the second game_over below has the same name and replaces it
def game_over(board):
	size = len(board)
	for x in range(0, size):
		size_row = len(board[x])
		for y in range(0, size_row):	
			if( board[x][y] == 0):
				return False
	return True


# The 5 checks look at 2 neighbours next to each other around the circle (x, y)
# An empty neighbour (0) counts as a different color here, so it can return True without a full triangle
def game_over(board, color, x, y, z ):		#check if the last player lost the game because he has formed a triangle of different colors
	# Left and below left
	if board[x][y-1] != color and board[x-1][y] != color and board[x][y-1] != board[x-1][y]:
		return True
	# Left and above left
	elif board[x][y-1] != color and board[x+1][y-1] != color and  board[x][y-1] != board[x+1][y-1]: 
		return True
	# Above left and above right
	elif board[x+1][y-1] != color and board[x+1][y] != color and board[x+1][y-1] != board[x+1][y]: 
		return True
	# Above right and right
	elif board[x+1][y] != color and board[x][y+1] != color and board[x+1][y] != board[x][y+1]:
		return True
	# Right and below right. The last part compares a value with itself so this check is never True
	elif board[x][y+1] != color and board[x-1][y+1] != color and board[x][y+1] != board[x][y+1]: 
		return True
	else:
		return False

# Returns a list of (x, y, z) around the circle (x, y), color and z are not used
def available_possible_position_simple(board, color, x , y, z):   #generate a list of random position without the color associated to it.
	possible_moves = []
	# The 6 neighbours: left, right, below left, above right, above left and below right
	move_list = [[x,y-1],[x,y+1],[x-1,y],[x+1,y],[x+1,y-1],[x-1,y+1]]
	# check all adjacent possibilities
	for i in range(len(move_list)):
		move_set = move_list[i]
		x_move = move_set[0]
		y_move = move_set[1]
		# z comes from the length of the row
		z_move = len(board[x_move]) - y_move - 1
		if is_valid(board, x_move, y_move, z_move):
			possible_moves.append((x_move, y_move, z_move))
	
	return possible_moves

# Same as available_possible_position_simple but it takes the last move as a string
def available_possible_position(board, last_move):   #generate a list of random position without the color associated to it.
	color, x, y, z = move_format(last_move)
	possible_moves = []
	move_list = [[x,y-1],[x,y+1],[x-1,y],[x+1,y],[x+1,y-1],[x-1,y+1]]
	# check all adjacent possibilities
	for i in range(len(move_list)):
		move_set = move_list[i]
		x_move = move_set[0]
		y_move = move_set[1]
		z_move = len(board[x_move]) - y_move - 1
		if is_valid(board, x_move, y_move, z_move):
			possible_moves.append((x_move, y_move, z_move))
	
	return possible_moves

# Try every color on every free neighbour of last_move and return the best [color, x, y, z]
# Returns [0,0,0,0] when no neighbour is free
def best_move(board, last_move):
	bestval = -1000
	best_complete_move = [0,0,0,0]  # move with color
	possible_moves = available_possible_position(board, last_move)
	# out is not defined anywhere, python stops here with a NameError
	out(possible_moves)         # check out of bound
	
	for move in possible_moves:  	# going through all the possible moves
		for color in colors:
			x , y , z = move
			# Put the move on the board, score it, then remove it so the board stays the same
			place_move(board, color, x, y, z)
			move_score = minimax(board, color, x, y, z,  0 , False, -1000, 1000 )
			delete_move(board, color, x, y, z)
			if( move_score > bestval):
				best_complete_move = [color, x, y, z]
				bestval = move_score
	return best_complete_move


# Score the board after the move (color, x, y, z) by looking 3 moves ahead
# who_is_playing True means it is our turn (keep the biggest score), False means the opponent (keep the smallest)
# alpha is the best score we already have, beta the best score the opponent already has
def minimax( board, color, x, y , z, depth , who_is_playing, alpha, beta ):
	# Stop at depth 3 or when this move finished the game
	if depth == 3 or game_over(board, color, x, y, z) == True:
		return static_value_state(board, color, x, y, z)

	if who_is_playing == True:
		best = -1000
		# last_move is the global from the bottom of the file, not the move just played in this branch
		possible_moves = available_possible_position(board, last_move)

		for move in possible_moves:  	# going through all the possible moves
			for color in colors:
				x , y , z = move
				place_move(board, color, x, y, z)
				actual_score_M = minimax(board, color, x , y , z,  depth+1, False, alpha, beta)
				best = max(best, actual_score_M)
				alpha = max(alpha, best)
				delete_move(board, color, x, y, z)
				# The opponent will never let us reach this branch, no need to look at the rest
				if beta <= alpha:
					break
			if beta <= alpha:
					break
		return best 
	elif who_is_playing == False :
		# Turn of the opponent
		best = 1000
		possible_moves = available_possible_position(board, last_move)
		for move in possible_moves:  	# going through all the possible moves
			for color in colors:
				x , y , z = move
				place_move(board, color, x, y, z)
				# Passes False again, so after the first move only the opponent plays in the search
				actual_score_m = minimax(board, color, x , y , z,  depth+1, False, alpha, beta)
				best = min(best, actual_score_m)
				# beta should be updated here, not alpha
				alpha = min(beta, best)
				delete_move(board, color, x, y, z)
				if beta <= alpha:
					break
			if beta <= alpha:
					break
		return best 

#intelligently choose a move
# Return the move as the string "(color,x,y,z)", called once at the bottom of the file
def choose_move(board, last_move):
	color, x_possibility, y_possibility, z_possibility = 0,0,0,0
	# board is empty, choose a random spot on the board
	if last_move == "null":
		color, x_possibility, y_possibility, z_possibility = generate_random_move(board, last_move)
	else:
		color, x_possibility, y_possibility, z_possibility = best_move(board, last_move)

	choice = "(" + str(color) + "," + str(x_possibility) + "," + str(y_possibility) + "," + str(z_possibility) + ")"
	return choice


# randomly generate moves on the board
# last_move is not used, returns (color, x, y, z)
def generate_random_move(board, last_move):
	x_possibility = randint(1, len(board)-2) # can't place at x = 0, and can't place at x = full height
	width = len(board[x_possibility])		 # get width of board at x, aka y_max
	y_possibility = randint(1, width-2)		 # generate random y_possibility at height = x
	color = randint(1,3)					 # generate random color to place down
	z_possibility = width - y_possibility - 1 # z value should just be width - y_possibility
	return (color, x_possibility, y_possibility, z_possibility)

# Return True if the circle (x, y) is empty and inside the board
def is_valid(board, x, y, z):
	# Only for debugging, not used
	thing = str(x) + "," + str(y) + "," + str(z)
	# check board at (x, y, z) is empty or not
	# Row 1 is the longest row, it has 2 border circles
	size = len(board[1]) - 2
	boundary = size + 2

	# check if position is in the playable region
	if x + y + z > boundary:
		return False

	# check if position is empty
	if board[x][y] != 0:
		return False

	return True

# Write the color c on the board, z is not needed
def place_move(board,c,x,y,z):
	board[x][y] = c

# Put the circle back to empty
def delete_move(board, c, x, y, z):
	board[x][y] = 0

# Input looks like "[13][302]...[121212]LastPlay:(1,2,2,2)" or "LastPlay:null" for the first move
msg = "Given board " + sys.argv[1] + "\n" #Get input
# "L" is the first letter of LastPlay
board = msg.split("L")[0] #Get the board as a raw string
board = [[int(x) for x in list(line[:-1])] for line in board.split("[")[1:]] #Convert to a list of lists of ints
# AtroposGame sends the top row first, after this board[0] is the bottom border
board = list(reversed(board)) #reverse the board
# 12 removes "Given board ", 8 removes "astPlay:" and -1 removes the new line
last_move = msg[12:].split("L")[1][8:-1] #Parse out last move
#perform intelligent search to determine the next move
chosen_move = choose_move(board, last_move)
#print to stdout for AtroposGame
sys.stdout.write(chosen_move);
# As you can see Zook's algorithm is not very intelligent. He 
# will be disqualified.
