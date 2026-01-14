# 2026-01-12
# 1063 : Silver III

# 체스판에 킹의 위치, 돌의 위치, 킹의 이동 큐가 주어질때 킹과 돌의 마지막 위치
# 체스판을 나갈 경우 무시
# 돌이 있는 칸으로 이동할 경우 돌을 킹이 이동한 방향으로 한 칸 이동

# 입력 ( 가로 A - H, 세로 1-8 )
# A-H를 아스키로 취급 하여 1-8로 변환
king_pos, stone_pos, n = input().split()
n = int(n)
king_pos_x = int(ord(king_pos[0]) - ord('A') + 1)   
king_pos_y = int(king_pos[1])
stone_pos_x = int(ord(stone_pos[0]) - ord('A') + 1)
stone_pos_y = int(stone_pos[1])

# 킹의 움직임 Dict
move_dict = {
    'R': (1,0),
    'L': (-1,0),
    'B': (0,-1),
    'T': (0,1),
    'RT': (1,1),
    'LT': (-1,1),
    'RB': (1,-1),
    'LB': (-1,-1)
}

def IsInBoard(x, y) -> bool:
    if 1 <= x <= 8 and 1 <= y <= 8: 
        return True
    return False


# 이동 큐
for _ in range(n):
    move = input()
    new_king_x = king_pos_x + move_dict[move][0]
    new_king_y = king_pos_y + move_dict[move][1]
    
    if(IsInBoard(new_king_x, new_king_y)):
        if new_king_x == stone_pos_x and new_king_y == stone_pos_y:
            new_stone_x = stone_pos_x + move_dict[move][0]
            new_stone_y = stone_pos_y + move_dict[move][1]
            if(IsInBoard(new_stone_x, new_stone_y)):
                stone_pos_x = new_stone_x
                stone_pos_y = new_stone_y
                king_pos_x = new_king_x
                king_pos_y = new_king_y
        else:
            king_pos_x = new_king_x
            king_pos_y = new_king_y                
            
# 출력
print(f"{chr(king_pos_x + ord('A') - 1)}{king_pos_y}")
print(f"{chr(stone_pos_x + ord('A') - 1)}{stone_pos_y}")