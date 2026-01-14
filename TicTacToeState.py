# class that implements a state and the playing logic of the TicTacToe game.

try:
    # If Square.py defines: class Square: EMPTY=' ', X='X', O='O'
    from Square import Square as _SquareClass
except Exception:
    _SquareClass = None

import Square as _SquareModule  # also load the module to support module-level constants

# Resolve marks no matter how Square.py was written
EMPTY = getattr(_SquareClass, 'EMPTY', getattr(_SquareModule, 'EMPTY', ' '))
X     = getattr(_SquareClass, 'X',     getattr(_SquareModule, 'X',     'X'))
O     = getattr(_SquareClass, 'O',     getattr(_SquareModule, 'O',     'O'))

from TicTacToeAction import TicTacToeAction


class TicTacToeState:
    # Updates the utility value.
    def updateUtility(self):
        # print ("Updates the utility value.")
        # TODO The utility value for the TicTacToe game is defined as follows:
        #   - if player has three marks in a row, it is 1
        #   - if the other player has three marks in a row, it is -1
        #   - otherwise it is 0
        #   Note that "three marks in a row" can be a row, a column, or a diagonal.
        #   So first find any line of 3 identical non-empty marks; if it is self.player, set +1, else -1.

        lines = [
            (0,1,2),(3,4,5),(6,7,8),      # rows
            (0,3,6),(1,4,7),(2,5,8),      # columns
            (0,4,8),(2,4,6)               # diagonals
        ]
        self.utility = 0  # default
        for a, b, c in lines:
            if self.field[a] != EMPTY and self.field[a] == self.field[b] == self.field[c]:
                if self.field[a] == self.player:
                    self.utility = 1
                else:
                    self.utility = -1
                return  # stop as soon as someone wins

    # Default constructor.
    def __init__(self):
        self.field = []  # < The field, nine squares: 0..2 top row, etc.
        for _ in range(9):
            self.field.append(EMPTY)
        self.player = X              # < The "max" player (computer in Main). Either X or O.
        self.playerToMove = X        # < Whose turn it is right now.
        self.utility = 0             # < +1 win for self.player, -1 loss for self.player, else 0.

    def clone(self):
        # simple helper to copy a state without side effects
        s = TicTacToeState()
        s.field = self.field.copy()
        s.player = self.player
        s.playerToMove = self.playerToMove
        s.utility = self.utility
        return s

    def getActions(self):
        #  TODO For the TicTacToe game, there is one valid action
        #   for each empty square. The action has the empty position
        #   and the mark of the player to move.
        actions = []
        for idx, cell in enumerate(self.field):
            if cell == EMPTY:
                actions.append(TicTacToeAction(self.playerToMove, idx))
        return actions

    def getUtility(self):
        return self.utility

    def getResult(self, action):
        # TODO Create a new state and copy all the contents of the current state
        #  to the new one (in particular the field and the player).
        #  The player to move must be switched. Then incorporate the action into
        #  the field of the new state. Finally, compute the utility of the new state using updateUtility().
        next_state = self.clone()

        # place the mark if empty (assume legal input)
        pos = action.getPosition()
        if next_state.field[pos] == EMPTY:
            next_state.field[pos] = action.getPlayer()

        # switch turn X <-> O
        next_state.playerToMove = (O if self.playerToMove == X else X)

        # recompute utility after the move
        next_state.updateUtility()
        return next_state

    def isTerminal(self):
        # TODO Hint: the utility value has specific values if one of
        #  the players has won, which is a terminal state. However,
        #  you will also have to check for terminal states in which
        #  no player has won, which can not be inferred immediately
        #  from the utility value.
        if self.utility != 0:
            return True  # someone won
        # draw if no empty squares remain
        return all(cell != EMPTY for cell in self.field)

    def printresult(self):
        s = "" + self.field[0] + "|" + self.field[1] + "|" + self.field[2] + "\n"
        s += "-+-+-\n"
        s += self.field[3] + "|" + self.field[4] + "|" + self.field[5] + "\n"
        s += "-+-+-\n"
        s += self.field[6] + "|" + self.field[7] + "|" + self.field[8] + "\n"
        print(s)
