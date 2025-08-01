board={"7":"","8":"","9":"",
       "4":"","5":"","6":
       "1":"","2":"","3": }
board_key=[]
for key in board:
    board.append(key)
    def printboard(board):
        print(board["7"]+"l"+board["8"]+"l"+board["9"])
        print("-+-+-")
        print(board["4"]+"l"+board["5"]+"l"+board["6"])
        print("-+-+-")
        print(board["1"]+"l"+board["2"]+"l"+board["3"])
        print("-+-+-")
    def game():
        turn="x"
        count=0
        for i in range(10):
            printboard(board)
            print("it is your turn "+turn+"where u want to move")
            continue
        if cont>=5:
            move=input()
            if board(move)=="":
                board(move)==turn
                count +=1
            else:
                print("tis place is already filled")
                continue
            if board["7"]==board["8"]==board["9"]!="":
                print("game over")
                print("******"+turn+"won *****")
                break
            elif board["4"]==board["5"]==board["6"]!="":
                print("game over")
                print("******"+turn+"won *****")
                break
            elif board["1"]==board["2"]==board["3"]!="":
                print("game over")
                print("******"+turn+"won *****")
                break
            elif board["1"]==board["4"]==board["7"]!="":
                print("game over")
                print("******"+turn+"won *****")
                break
            elif board["2"]==board["5"]==board["8"]!="":
                print("game over")
                print("******"+turn+"won *****")
                break
            elif board["3"]==board["6"]==board["9"]!="":
                print("game over")
                print("******"+turn+"won *****")
                break
            elif board["7"]==board["5"]==board["3"]!="":
                print("game over")
                print("******"+turn+"won *****")
                break
            elif board["1"]==board["5"]==board["9"]!="":
                print("game over")
                print("******"+turn+"won *****")
                break
            if count==9:
                print('game over')
                print("tie")
            if turn=="x":
                turn=="o"
            else:
                turn:"x"
    restart=input("do u want to play again")
    if restart=="y"or"Y":
        for key in board_key:
            board[key]=""
        game()
        if _name_=="_main_":
            game()
