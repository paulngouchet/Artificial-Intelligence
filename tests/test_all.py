# python -m pytest tests. The network is never trained here
import os
import random
import runpy
import subprocess
import sys

import numpy as np
import pytest

root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, root)
import Game_AI as game


def empty_board(size):
    # Only the border is colored, like the board that AtroposGame sends
    rows = ['13'] + [None] * size
    for i in range(1, size + 1):
        rows[i] = ('3' if i % 2 else '1') + '0' * i + ('3' if i % 2 else '2')
    return ''.join('[' + r + ']' for r in rows) + '[' + ('12' * size)[:size + 1] + ']'


def text(board, last):
    rows = [board[0][1:]] + board[1:]
    return ''.join('[' + ''.join(map(str, r)) + ']' for r in reversed(rows)) + 'LastPlay:' + last


def test_games_against_a_random_player():
    random.seed(1)
    for size in (4, 5, 6):
        for turn in range(3):
            board, last = game.read_board(empty_board(size) + 'LastPlay:null')
            for step in range(size * size):
                if game.board_full(board): break
                around = [] if last == 'null' else game.available_possible_position_simple(board, *game.move_format(last))
                legal = around or game.all_open_positions(board)
                if step % 2 == 0:
                    # A new process for each move, like the real game
                    out = subprocess.run([sys.executable, os.path.join(root, 'Game_AI.py'), text(board, last)], capture_output=True, text=True, check=True).stdout
                    color, x, y, z = game.move_format(out)
                else:
                    color, (x, y, z) = random.randint(1, 3), random.choice(legal)
                assert (x, y, z) in legal and color in (1, 2, 3)
                if game.game_over(board, color, x, y, z):
                    if step % 2 == 0:
                        # We only lose when every move loses
                        assert all(game.game_over(board, c, *m) for m in legal for c in (1, 2, 3))
                    break
                game.place_move(board, color, x, y, z)
                last = '(%d,%d,%d,%d)' % (color, x, y, z)


def test_wrong_argument():
    assert subprocess.run([sys.executable, os.path.join(root, 'Game_AI.py')], capture_output=True).returncode != 0


def test_network_forward():
    import Neural_network as net
    n = net.Neural_Network()
    assert n.forward(net.x).shape == (3, 1)
    params = n.getParams()
    n.setParams(params)
    assert np.array_equal(n.getParams(), params)
    z = np.linspace(-20, 20, 50)
    assert np.allclose(n.sigmoidPrime(z), np.exp(-z) / (1 + np.exp(-z)) ** 2)
    with np.errstate(over='ignore'):
        assert n.sigmoidPrime(np.array([-800.0]))[0] == 0


class Webcam:
    # 2 frames with the shape of paper_1.png, then no frame
    def __init__(self, frames): self.frames = frames
    def read(self): return (True, self.frames.pop()) if self.frames else (False, None)
    def release(self): pass


@pytest.fixture
def cv(monkeypatch, tmp_path):
    import cv2
    monkeypatch.chdir(tmp_path)
    frame = np.zeros((480, 640, 3), np.uint8)
    frame[140:340, 200:440] = (90, 160, 255)
    monkeypatch.setattr(cv2, 'VideoCapture', lambda n: Webcam([frame.copy(), frame.copy()]))
    for name in ('imshow', 'destroyAllWindows'): monkeypatch.setattr(cv2, name, lambda *a: None)
    monkeypatch.setattr(cv2, 'waitKey', lambda n: -1)
    texts = []
    monkeypatch.setattr(cv2, 'putText', lambda img, t, *a: texts.append(t))
    return cv2, texts


def test_hand_gesture(cv):
    cv2, texts = cv
    script = os.path.join(root, 'HandGesture_Detection.py')
    with pytest.raises(SystemExit): runpy.run_path(script)
    picture = np.full((480, 640, 3), 255, np.uint8)
    cv2.imwrite('paper_1.png', picture)
    with pytest.raises(SystemExit): runpy.run_path(script)
    picture[140:340, 200:440] = 0
    cv2.imwrite('paper_1.png', picture)
    runpy.run_path(script)
    assert texts == ['paper hand', 'paper hand']
