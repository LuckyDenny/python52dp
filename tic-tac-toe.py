# board = [1,2,3,4,5,6,7,8,9]
# players = {}
#
#
# def selectPlayer():
#     why_player = int(input("Ким будеш грати:? Х - 1, O - 2: "))
#     if why_player == 1:
#         players.update({"p1":"X", "p2":"O"})
#     else:
#         players.update({"p2":"X", "p1":"O"})
#     return players
#
# game_players = selectPlayer()
#
# def boardPrint(board):
#     print("", board[0], "|", board[1], "|", board[2])
#     print("---|---|---")
#     print("", board[3], "|", board[4], "|", board[5])
#     print("---|---|---")
#     print("", board[6], "|", board[7], "|", board[8])
#
# def stepPlayer1():
#     step = int(input("В яку клітинку ходити:?"))
#     if board[step - 1] not in ["X", "O"]:
#         board[step - 1] = "X"
#     else:
#         print("Ця клітинка зайнята!!!")
#
#
# def stepPlayer2():
#     step = int(input("В яку клітинку ходити:?"))
#     if board[step - 1] not in ["X", "O"]:
#         board[step - 1] = "O"
#     else:
#         print("Ця клітинка зайнята!!!")
#
# def checkWin():
#     if board[0] == board[1] == board[2]:
#         return True
#     if board[3] == board[4] == board[5]:
#         return True
#     if board[6] == board[7] == board[8]:
#         return True
#     if board[0] == board[3] == board[6]:
#         return True
#     if board[1] == board[4] == board[7]:
#         return True
#     if board[2] == board[5] == board[8]:
#         return True
#     if board[0] == board[4] == board[8]:
#         return True
#     if board[2] == board[4] == board[6]:
#         return True
#     return False
#
# while True:
#     boardPrint(board)
#     stepPlayer1()
#     boardPrint(board)
#     if checkWin():
#         print("Гра заверщина")
#         break
#     stepPlayer2()
#     if checkWin():
#         print("Гра заверщина")
#         break
