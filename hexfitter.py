from math import ceil

def straightenGrid(grid:list):
    return [[grid[y+((7-x)//2)][x] for x in range(7)] for y in range(6)]

def printGrid(grid:list):
    grade = straightenGrid(grid)
    for y in range(len(grade)*2+1):
        for x in range(len(grade[0])):
            yAtual = y//2
            if x%2 == 1 and y%2 == 0:
                yAtual = (y//2)-1
            if yAtual < 0 or yAtual >= len(grade):
                print("    ",end="")

            else:
                print(f"[{grade[yAtual][x]}{grade[yAtual][x]}]",end="")
        print()


def rotate_coord_hex(coords:tuple, n:int):
    n = n%6
    new = coords
    for x in range(n):
        new = (-new[1], new[0] + new[1])
    return new
    
def FitPiece(piece:list, rot:int, pos:tuple, grid:list, code:str):
    new = [linha.copy() for linha in grid]
    rotated_piece = map((lambda a: rotate_coord_hex(a, rot)), piece)
    cont = 0
    for block in rotated_piece:
        if not((0 <= pos[0]+block[0] < len(grid)) and
                (0 <= pos[1]+block[1] < len(grid[0]))):
            return None
        elif grid[pos[0]+block[0]][pos[1]+block[1]] != " ":
            return None
        else:
            cont += 1
            new[pos[0]+block[0]][pos[1]+block[1]] = code
    return new

def FitGrid(grid:list, queue:list, shape_dictionary:dict, shape_codes:dict):
    size = (len(grid),len(grid[0]))
    atual = queue[0]
    ret = []
    for x in range(size[0]):
        for y in range(size[1]):
            for r in range(6):
                result = FitPiece(shape_dictionary[atual],r,(y,x),grid, shape_codes[atual])
                if result != None:
                    if len(queue) > 1:
                        solutions = FitGrid(result, queue[1:],shape_dictionary,shape_codes)
                        if solutions != []:
                            for solution in solutions:
                                ret.append(solution)
                    else:
                        print("Solução encontrada!")
                        printGrid(result)
                        ret.append(result)
    return ret

def SolveGrid(grid:list, shape_dictionary:dict, shapes:dict):
    cont = 0
    queue = []
    shape_codes = dict()
    for shape in shapes.keys():
        for i in range(shapes[shape]):
            queue.append(shape)
        cont +=1
        shape_codes[shape] = str(cont)
    print("Legenda:")
    for chave in shape_codes.keys():
        print(f"{shape_codes[chave]}: {chave}")
    #if sum(map(len,queue)) > sum(map(lambda a: a.count(" "), grid)):
    #    print(sum(map(len,queue)))
    #    print(sum(map(lambda a: a.count(" "), grid)))
    #    print(f"Sem solução, mais quadrados do que espaços, tire peças.")
    #    return
    #else:
    queue.sort(key=len, reverse=True)
    solutions = FitGrid(grid,queue,shape_dictionary,shape_codes)
    if solutions == []:
        print("Sem solução encontrada pra todas as peças")
    else:
        i = 0
        for solução in solutions:
            i +=1
            print(f"Solução num {i}")
            printGrid(solução)


hex_size = (7,9)

grid = [[" " for x in range(hex_size[0])] for y in range(hex_size[1])]

shapes = {'Triangle': [(0,0),(1,-1),(1,0)],
          'Wiggle3': [(0,0),(1,-1),(2,-1)],
          'Wiggle4': [(0,0),(1,-1),(2,-1),(3,-2)],
          'Wiggle5': [(-1,0),(0,0),(1,-1),(2,-1),(3,-2)],
          'Square': [(0,0),(1,0),(1,1),(0,1)],
          'Wing5': [(0,0),(-2,2),(-1,1),(1,0),(2,0)],
          "BWing5": [(0,0),(-1,1),(1,0),(-2,2)],
          "Gota":[(0,0),(0,1),(1,0),(2,0),(0,2),(2,1),(1,2)],
          "LetraV":[(0,0),(0,1),(1,0),(2,0),(0,2)],
          "Tridente":[(0,0),(0,-1),(0,1),(1,-1),(-1,0),(2,-2),(-2,0),(2,-3),(-2,-1)],
          "YAberto":[(0,0),(-1,0),(+1,-1),(+1,0),(+2,0)]}


for x in range(hex_size[0]):
    for y in range(hex_size[1]):
        if  (y <= ceil(2 -0.5*x)) or (y > 9-ceil((0.5*x+0.5))):
            grid[y][x] = "V"


print("Começando, por favor espere")

SolveGrid(grid,shapes,{'Wing5':1,"Triangle":1,"Wiggle3":1,"BWing5":1,"Gota":1,"Tridente":1,"YAberto":1,"LetraV":1})
#SolveGrid(grid,shapes,{"BWing5":1})