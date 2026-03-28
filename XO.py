board = [ ['1' , '2' , '3' ],
          ['4' , '5' , '6' ],
          ['7' , '8' , '9' ] ]

keys = { 1 : [0,0] , 2 : [0,1] , 3 : [0,2] , 4 : [1,0] , 5 : [1,1] , 6 : [1,2] , 7 : [2,0] , 8 : [2,1], 9 : [2,2] }

post = [1,2,3,4,5,6,7,8,9]

def disp():
    for i in range(3):
        for j in range(3):
                print(board[i][j] , end = ' ')
        print()

def position() :
         pos=int(input())
         rp = keys[pos]
         return rp

def turn( plr , rp ) :
    if (plr == 'X' or plr == 'O') and (board[rp[0]][rp[1]] != 'X' and board[rp[0]][rp[1]] != 'O'):
         board[rp[0]][rp[1]] = plr
         
def win():
      if board[0][0] == board[0][1] == board[0][2]  or board[1][0] == board[1][1] == board[1][2] or board[2][0] == board[2][1] == board[2][2] or board[0][0] == board[1][0] == board[2][0] or board[0][1] == board[1][1] == board[2][1] or board[0][2] == board[1][2] == board[2][2] or board[0][0] == board[1][1] == board[2][2] or board[0][2] == board[1][1] == board[2][0]:
          return True
      else :
          return False

def play():
     plr = 'X'
     while True :
        rp = position()
        turn(plr,rp)
        disp()
        if win() :
            print('Player X wins')
            break
        else:
             rp =  position()
             plr='O'
             turn(plr, rp)
             disp()
             if win():
                  print('Player O wins')
                  break
             else:
                  plr = 'X'
                  continue
play()