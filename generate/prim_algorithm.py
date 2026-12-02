import random
import config
from generate.maze_generate import *

#copy by recursive_backtracker

def algorithm_prim(size):
    dirList=[(1,0),(-1,0),(0,1),(0,-1)]  #crear una lista amb 4 direcció
    rng = random.Random(config.random_seed)
    maze=generate_empty_cell_maze(size)  #generar un laberint cel·la vacis
    #buscar una cel·la a l'azar per comenzar, guardar la posició i visitarla
    pos=(rng.randint(0,size-1),rng.randint(0,size-1))
    maze[pos[1]][pos[0]].visited=True
    pos_list=[pos]  #crear una lista per guardar el stack
    while pos_list!=[]:  #repetir fins que no quedi cap casellela sense visitar
        rng.shuffle(dirList) #reordenar la lista de direcció aleatoriament
        for dir in dirList:  #anar provant de la lista de driecció si son posibles les direccións
            x,y=pos
            d1,d2=dir
            if x+d1>=size or x+d1<0 or y+d2>=size or y+d2<0:  #evitar que vagi fora del laberint
                pass
            elif not maze[y+d2][x+d1].visited:  #si la cel·la no està visitada, visitala i tranca la paret entre mig
                change_wall(maze, pos, dir, 0)
                pos=(x+d1,y+d2)
                pos_list.append(pos)
                maze[pos[1]][pos[0]].visited=True  #asistir que la cel·la està visitada
                break
        else:  #en cas no ha trobat cap direeció posible, retorna a la posició anterior.
            pos_list.remove(pos) #s'eleminia la posició acutual de la lista
        if pos_list!=[]:
            pos=rng.choice(pos_list) #s'agafa un pos a l'azar de la lista
        
    maze=cell_to_grid(maze) #pasar de cel·la a graella
    return maze

def animation_prim(size):
    dirList=[(1,0),(-1,0),(0,1),(0,-1)]  #crear una lista amb 4 direcció
    rng = random.Random(config.random_seed)
    maze=generate_empty_cell_maze(size)  #generar un laberint cel·la vacis
    #buscar una cel·la a l'azar per comenzar, guardar la posició i visitarla
    pos=(rng.randint(0,size-1),rng.randint(0,size-1))
    maze[pos[1]][pos[0]].visited=True
    pos_list=[pos]  #crear una lista per guardar el stack
    pos_init=pos
    new_maze=cell_to_grid(maze) #pasar de cel·la a graella
    new_maze[pos_init[1]*2+1][pos_init[0]*2+1]=4 #marcar el punt d'origen (no serveix per a res...)
    yield new_maze
    while pos_list!=[]:  #repetir fins que no quedi cap casellela sense visitar
        rng.shuffle(dirList) #reordenar la lista de direcció aleatoriament
        for dir in dirList:  #anar provant de la lista de driecció si son posibles les direccións
            x,y=pos
            d1,d2=dir
            if x+d1>=size or x+d1<0 or y+d2>=size or y+d2<0:  #evitar que vagi fora del laberint
                pass
            elif not maze[y+d2][x+d1].visited:  #si la cel·la no està visitada, visitala i tranca la paret entre mig
                change_wall(maze, pos, dir, 0)
                pos=(x+d1,y+d2)
                pos_list.append(pos)
                maze[pos[1]][pos[0]].visited=True  #asistir que la cel·la està visitada
                break
        else:  #en cas no ha trobat cap direeció posible, retorna a la posició anterior.
            pos_list.remove(pos) #s'eleminia la posició acutual de la lista
        if pos_list!=[]:
            pos=rng.choice(pos_list) #s'agafa un pos a l'azar de la lista
        new_maze=cell_to_grid(maze) #pasar de cel·la a graella
        if pos_list!=[]:
            new_maze[pos_list[0][1]*2+1][pos_list[0][0]*2+1]=3
        for i in range(1,len(pos_list)):
            new_maze[pos_list[i][1]*2+1][pos_list[i][0]*2+1]=3
        new_maze[pos_init[1]*2+1][pos_init[0]*2+1]=4 #marcar el punt d'origen (no serveix per a res...)
        new_maze[pos[1]*2+1][pos[0]*2+1]=2
        yield new_maze
    new_maze=cell_to_grid(maze) #pasar de cel·la a graella
    new_maze[pos_init[1]*2+1][pos_init[0]*2+1]=4 #marcar el punt d'origen (no serveix per a res...)
    yield new_maze