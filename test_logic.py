from game_logic import TicTacToeGame, MatchManager, minimax

def test_game_logic():
    game = TicTacToeGame()
    # Test win condition
    game.make_move(0, 'X')
    game.make_move(1, 'X')
    game.make_move(2, 'X')
    assert game.current_winner == 'X'
    print("Game logic win test passed!")

def test_minimax():
    game = TicTacToeGame()
    # X is about to win
    game.make_move(0, 'X')
    game.make_move(1, 'X')
    # O should block X at 2
    move = minimax(game, 'O', 'O')['position']
    assert move == 2
    print("Minimax test passed!")

def test_match_manager():
    mm = MatchManager('User vs User', 3)
    mm.record_round_result('X')
    mm.record_round_result('X')
    assert mm.winner == 'X'
    assert mm.current_round == 3
    print("Match manager test passed!")

if __name__ == "__main__":
    test_game_logic()
    test_minimax()
    test_match_manager()
