
TEMPLATE_FIELD = '|e|e|e|\n|e|e|e|\n|e|e|e|\n'
HUGE_NUMBER = 1000000


class AlphaBetaNode(object):
    def __init__(self):
        pass

    def generate_children(self):
        pass

    def is_max_node(self):
        pass

    def is_end_state(self):
        pass

    def value(self):
        pass


class TicTacToe(AlphaBetaNode):

    def __init__(self, state, crosses_turn):
        super().__init__()
        self.state = state
        self.crosses_turn = crosses_turn

    def is_end_state(self):
        return ('?' not in self.state) or self.won('x') or self.won('o')

    def won(self, c):
        triples = [
            self.state[0:3],
            self.state[3:6],
            self.state[6:9],
            self.state[::3],
            self.state[1::3],
            self.state[2::3],
            self.state[0] + self.state[4] + self.state[8],
            self.state[2] + self.state[4] + self.state[6]
        ]

        combo = 3 * c
        return combo in triples

    def __str__(self):
        field = TEMPLATE_FIELD

        for c in self.state:
            field = field.replace('e', c, 1)

        return field

    def is_max_node(self):
        return self.crosses_turn

    def generate_children(self):
        children = []

        if self.is_end_state():
            return children

        if self.crosses_turn:
            player = 'x'
        else:
            player = 'o'

        for i in range(len(self.state)):
            if self.state[i] == '?':
                new_state = self.state[:i] + player + self.state[i + 1:]

                child = TicTacToe(new_state, not self.crosses_turn)
                children.append(child)

        return children

    def value(self):
        if self.won('x'):
            return 1

        if self.won('o'):
            return -1

        return 0


def alpha_beta_value(node, pruning=True, ordering=False, stats=None):
    if stats is None:
        stats = {"calls": 0}

    if node.is_max_node():
        return max_value(node, -HUGE_NUMBER, HUGE_NUMBER,
                         pruning, ordering, stats)

    return min_value(node, -HUGE_NUMBER, HUGE_NUMBER,
                     pruning, ordering, stats)


def get_children(node, ordering):
    children = node.generate_children()

    if ordering:
        # Center, corners, then edges
        positions = [4, 0, 2, 6, 8, 1, 3, 5, 7]
        ordered_children = []

        for position in positions:
            for child in children:
                if child.state[position] != node.state[position]:
                    ordered_children.append(child)

        return ordered_children

    return children


def max_value(node, alpha, beta, pruning=True,
              ordering=False, stats=None):

    if stats is None:
        stats = {"calls": 0}

    stats["calls"] += 1

    if node.is_end_state():
        return node.value()

    v = -HUGE_NUMBER

    for child in get_children(node, ordering):
        v = max(v, min_value(child, alpha, beta,
                             pruning, ordering, stats))

        alpha = max(alpha, v)

        if pruning and alpha >= beta:
            return v

    return v


def min_value(node, alpha, beta, pruning=True,
              ordering=False, stats=None):

    if stats is None:
        stats = {"calls": 0}

    stats["calls"] += 1

    if node.is_end_state():
        return node.value()

    v = HUGE_NUMBER

    for child in get_children(node, ordering):
        v = min(v, max_value(child, alpha, beta,
                             pruning, ordering, stats))

        beta = min(beta, v)

        if pruning and alpha >= beta:
            return v

    return v
