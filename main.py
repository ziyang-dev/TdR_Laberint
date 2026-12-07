"""import numpy as np
import config
import psutil

from data_collector import collect_data, repeat_collection
from chart_manager import *

from runs_info_safety import verify_runs_safety, delete_Uinfo

from data_manager import creatDB, convert_to_txt, load_run_id, load_determined_run_info, save_maze
creatDB()

p=psutil.Process()

try:
    p.cpu_affinity([2])
    print(f"Connect Python whit {p.cpu_affinity()} cpu affinity")
except:
    raise Exception ("Can not conect de cpu affinity")


'''from generate.recursive_backtracker import algorithm_recursive_backtracker
from generate.prim_algorithm import algorithm_prim
from generate.binary_tree import algorithm_binary_tree
from generate.sidewinder import algorithm_sidewinder
from generate.recursive_division import algorithm_recursive_division
from generate.wilson_algorithm import algorithm_wilson
from generate.braid_maze import braid_maze_break_wall_method, braid_maze_generate_wall_method
from generate.unsolvablem_maze import unsolvablem_maze'''


s_list=['k',9,19,39,79,159]
e_list=['k',-10,-20,-40,-80,-160]

for size in [1,3,5]:
    id_list=[]
    config.start_pos=(s_list[size],s_list[size])
    config.exit_pos=(e_list[size],e_list[size])
    star_id=1
    end_id=100
    for gen in [3]:
        for id in range(star_id,end_id+1):
            maze_id=f"M{gen}{size}{id:05d}"
            id_list.append(maze_id)
            '''match gen:
                case 1:
                    gen_maze=algorithm_recursive_backtracker
                case 2:
                    gen_maze=algorithm_prim
                case 3:
                    gen_maze=algorithm_binary_tree
                case 4:
                    gen_maze=algorithm_sidewinder
                case 5:
                    gen_maze=algorithm_recursive_division
                case 6:
                    gen_maze=algorithm_wilson
                case 7:
                    gen_maze=braid_maze_break_wall_method
                case 8:
                    gen_maze=braid_maze_generate_wall_method
                case 9:
                    gen_maze=unsolvablem_maze
            save_maze(gen_maze(config.maze_size_int[config.maze_size[str(size)]]),maze_id)
            print(f"saved maze: {maze_id}")'''

    del star_id,end_id,size,id, gen, maze_id

    repeat_collection(id_list,"all",5)

    print("collection done")

    i=1
    config.experiment_id=config.experiment_id[:4]+f"{i:04d}"

    for _ in verify_runs_safety(auto_generate_maze=True):
        print(i)
        if i >=100:
            break
        i+=1
        config.experiment_id=config.experiment_id[:4]+f"{i:04d}"

    print(delete_Uinfo())

    experiment_turn=int(config.experiment_id[2:4])+1
    config.experiment_id=config.experiment_id[:2]+f"{experiment_turn:02d}"+"0000"

print(f"Final experiment id: {config.experiment_id}")
config.connection.close()"""


"""from representation.maze_representation import drawGrid, drawAuxiliaryLines, drawGraph, draw_exit
from representation.graph_representation import *
from data_manager import load_maze
import pygame
import config

maze=load_maze("M1100006")[0]

#print(maze)
gridNumber=len(maze)
gridSize=config.windows_size//gridNumber #tamany de cada casella a un tamany enter
config.windows_size=gridSize*gridNumber #ajusta el tamany quitant les vores



pygame.init()
screen = pygame.display.set_mode((config.windows_size,config.windows_size))
pygame.display.set_caption(config.windowsCaptionText)
running = True
clock = pygame.time.Clock()


screen.fill(config.Color.background) #posar color de fons
if 0:
    maze_to_tree_graph3(maze)
elif 1:
    drawGrid(screen,maze,gridSize,gridNumber) #llamar a la funció per pintar el laberint
    #draw_exit(screen,gridSize,gridNumber)
else:
    drawGraph(screen,maze,gridSize,gridNumber) #llamar a la funció per pintar el laberint
    draw_exit(screen,gridSize,gridNumber, type="graph")
pygame.image.save(screen, "i05-02-03.png")

if False:
    drawAuxiliaryLines(screen,gridSize,gridNumber,config.windows_size) #dibuixar graella de auxiliar

pygame.display.update() #actualitzar per cada frame

while running:
    #Teclats per sortir
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running=False

pygame.quit()"""


'''from generate.recursive_backtracker import animation_recursive_backtracker
from generate.prim_algorithm import animation_prim
from generate.binary_tree import animation_binary_tree
from generate.sidewinder import animation_sidewinder
from generate.recursive_division import animation_recursive_division
from generate.wilson_algorithm import animation_wilson
from generate.braid_maze import animation_braid_maze_break_wall_method, animation_braid_maze_generate_wall_method
from generate.unsolvablem_maze import animation_unsolvablem_maze'''

'''from research.DFS import animation_DFS
from research.BFS import animation_BFS
from research.A_star import animation_A_star

from data_manager import load_maze

from representation.maze_animation import animate_maze_generation, animate_maze_research
import config
#animate_maze_generation(animation_recursive_backtracker(config.maze_size_int["large"]), 61)
animate_maze_research(animation_A_star(load_maze(f"M3300010")[0],config.start_pos, config.exit_pos, config.direction), "71-01")'''

'''from chart_manager import *
from data_manager import load_run_id
info_type="execution_time"'''
'''id_list=load_run_id(is_outlier="S", maze_category=1, solver_algorithm="DFS", maze_size=3)
lst=translate_title("run_id", info="execution_time", gen=1, sol="DFS", size=3)
chart_1gen1sol1size1info_runs(id_list,"execution_time", lst=lst)'''
'''for i in [1,3,5]:
    for info_type in ["execution_time", "memory_peak", "vertices_explored"]:
        id_list=load_run_id(is_outlier="S", maze_size=i)
        lst=translate_title("heap", info=info_type, size=i, extra="direction_order_inverted")
        chart_9gen3sol1size1info_heap(id_list,info_type, lst=lst)'''
'''for g in [7,8]:
    for i in [1,3,5]:
        id_list=load_run_id(is_outlier="S", maze_category=g, solver_algorithm="DFS", maze_size=i)
        lst=translate_title("pie", gen=g, sol="DFS", size=i, extra="direction_order_inverted")
        chart_1gen1sol1size1info_optim_pie(id_list,lst=lst)'''
'''for g in range(1,10):
    for i in [1,3,5]:
        for s in ["DFS","BFS","A_star"]:
            id_list=load_run_id(is_outlier="S", maze_category=g, solver_algorithm=s, maze_size=i)
            lst=translate_title("ver_time", gen=g, sol=s, size=i, extra="exit_center")
            chart_1gen1sol1size2info_ver_time(id_list,lst=lst)'''
'''for g in range(1,10):
    for i in [1,2,3,4,5]:
        id_list=load_run_id(is_outlier="S", maze_category=g, maze_size=i)
        lst=translate_title("3ver_time", gen=g, size=i)
        chart_1gen3sol1size2info_ver_time(id_list,lst=lst)'''
'''for g in range(1,10):
    for info_type in ["execution_time", "memory_peak", "vertices_explored"]:
        id_list=load_run_id(is_outlier="S", maze_category=g)
        lst=translate_title("5_size", gen=g,info=info_type)
        chart_1gen3sol5size1info(id_list,info_type,lst=lst)'''
'''for g in range(1,10):
    for i in [1,2,3,4,5]:
        for info_type in ["execution_time", "memory_peak", "vertices_explored"]:
            id_list=load_run_id(is_outlier="S", maze_category=g, maze_size=i)
            lst=translate_title("box", gen=g, size=i, info=info_type)
            chart_1gen3sol1size1info_box(id_list,info_type,lst=lst)'''

'''for g in [1]:
    for i in [1,2,3,4,5]:
        for info_type in ["execution_time", "memory_peak", "vertices_explored"]:
            id_list=load_run_id(is_outlier="S", maze_category=g, maze_size=i)
            lst=translate_title("3_sol", gen=g, size=i, info=info_type)
            chart_1gen3sol1size1info_maze(id_list,info_type,lst=lst)'''
'''for i in [1,2,3,4,5]:
    for s in ["DFS", "BFS", "A_star"]:
        for info_type in ["execution_time", "memory_peak", "vertices_explored"]:
            id_list=load_run_id(is_outlier="S", solver_algorithm=s, maze_size=i)
            lst=translate_title("bar", size=i, sol=s, info=info_type)
            chart_9gen1sol1size1info_bar(id_list, info_type, lst=lst)'''

# run_id,experiment_id,maze_id,solver_algorithm,is_solved, is_outlier, maze_size, maze_category
# execution_time, memory_peak, vertices_explored,movement_steps,is_optimal
#def translate_title(chart_type, *, info=None, gen=None, sol=None, size=None, extra=None):
#print("Done")
#import app