class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        def is_valid_group(row):
            seen  = set()
            for i in row:
                if i == ".": continue;
                if i in seen:
                    return False
                seen.add(i)
            return True
        
        for i in board:
            if not is_valid_group(i):
                return False
        
        for i in range(9):
            row=[]
            for j in board:
                row.append(j[i])
            if not is_valid_group(row):
                return False 
        
        for br in range(3):
            for bc in range(3):
                box=[]
                for sub_br in range(3):
                    for sub_bc in range(3):
                        box.append(board[3 * br + sub_br][3 * bc + sub_bc])
                if not is_valid_group(box):
                    return False
        
        return True
            


        
        

