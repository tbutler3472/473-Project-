
import unittest
from src.alphabeta import TicTacToe
from src.alphabeta import alpha_beta_value
from src.alphabeta import get_children
from testrunner import points


@points('AlphaBeta')
class MainTest(unittest.TestCase):

    def test_empty_board(self):
        self.longMessage = False
        empty_board = 3 * '???'
        state = TicTacToe(empty_board, True)

        self.assertEqual(0, alpha_beta_value(state))

    def test_x_advantage(self):
        self.longMessage = False
        current_board = 'xx?' + 'o??' + 'o??'
        state = TicTacToe(current_board, True)

        self.assertEqual(1, alpha_beta_value(state))

    def test_o_advantage(self):
        self.longMessage = False
        current_board = 'oo?' + 'x??' + 'x??'
        state = TicTacToe(current_board, False)

        self.assertEqual(-1, alpha_beta_value(state))


class AdditionalTest(unittest.TestCase):

    def test_row_win(self):
        state = TicTacToe('xxxoo????', False)
        self.assertTrue(state.won('x'))

    def test_column_win(self):
        state = TicTacToe('xo?xo?x??', False)
        self.assertTrue(state.won('x'))

    def test_diagonal_win(self):
        state = TicTacToe('xo??x?o?x', False)
        self.assertTrue(state.won('x'))

    def test_draw(self):
        state = TicTacToe('xxoooxxox', False)
        self.assertTrue(state.is_end_state())
        self.assertEqual(0, state.value())

    def test_empty_board_children(self):
        state = TicTacToe('?????????', True)
        self.assertEqual(9, len(state.generate_children()))

    def test_partial_board_children(self):
        state = TicTacToe('xx?o??o??', True)
        self.assertEqual(5, len(state.generate_children()))

    def test_terminal_board_children(self):
        state = TicTacToe('xxxoo????', False)
        self.assertEqual([], state.generate_children())

    def test_player_switching(self):
        state = TicTacToe('?????????', True)
        children = state.generate_children()

        for child in children:
            self.assertFalse(child.is_max_node())
            self.assertEqual(1, child.state.count('x'))

    def test_algorithm_agreement(self):
        boards = [
            TicTacToe('xx?o??o??', True),
            TicTacToe('oo?x??x??', False),
            TicTacToe('x???o????', True)
        ]

        for state in boards:
            minimax = alpha_beta_value(state, False, False)
            alpha_beta = alpha_beta_value(state, True, False)
            ordered = alpha_beta_value(state, True, True)

            self.assertEqual(minimax, alpha_beta)
            self.assertEqual(alpha_beta, ordered)

    def test_pruning_efficiency(self):
        state = TicTacToe('?????????', True)

        minimax_stats = {"calls": 0}
        alpha_beta_stats = {"calls": 0}

        alpha_beta_value(state, False, False, minimax_stats)
        alpha_beta_value(state, True, False, alpha_beta_stats)

        self.assertLess(
            alpha_beta_stats["calls"],
            minimax_stats["calls"]
        )

    def test_move_ordering(self):
        state = TicTacToe('?????????', True)
        children = get_children(state, True)

        self.assertEqual('????x????', children[0].state)
        self.assertEqual(9, len(children))

    def test_ordering_efficiency(self):
        state = TicTacToe('?????????', True)

        normal_stats = {"calls": 0}
        ordered_stats = {"calls": 0}

        alpha_beta_value(state, True, False, normal_stats)
        alpha_beta_value(state, True, True, ordered_stats)

        self.assertLess(
            ordered_stats["calls"],
            normal_stats["calls"]
        )


if __name__ == '__main__':
    unittest.main()
