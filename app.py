import config
def execut():
    global output_info
    random_seed_value = random_seed.get()
    maze_mode_value = maze_mode.get()
    size_value = size.get()
    animation_type_value = animation_type.get()
    generator_algorithm_value = generator_algorithm.get()
    solver_algorithm_value = solver_algorithm.get()
    with_label_value = bool(int(with_label.get()))
    colect_info_value = bool(int(colect_info.get()))
    error_output.pack_forget()
    output_info.pack_forget()
    try:
        config.random_seed = int(random_seed_value) if random_seed_value!= "" else None
        if size_value== "": int("text")
        size_value = int(size_value)
        if size_value<5 or size_value>100: int("text")
        match  animation_type_value:
            case "Clic manual":
                config.animation_type="click"
                config.ticks=60
            case "Automàtic-lent":
                config.animation_type="auto"
                config.ticks=4
            case "Automàtic-mitjà":
                config.animation_type="auto"
                config.ticks=30
            case "Automàtic-ràpid":
                config.animation_type="auto"
                config.ticks=120
        if maze_mode_value=="GENERACIÓ":
            match generator_algorithm_value:
                case "Recursive Backtracker":
                    gen=animation_recursive_backtracker(size_value)
                case "Algorisme de Prim	":
                    gen=animation_prim(size_value)
                case "Binary Tree":
                    gen=animation_binary_tree(size_value)
                case "Sidewinder":
                    gen=animation_sidewinder(size_value)
                case "Recursive Division":
                    gen=animation_recursive_division(size_value)
                case "Algorisme de Wilson":
                    gen=animation_wilson(size_value)
                case "Brain maze amb mètode de destrucció":
                    gen=animation_braid_maze_break_wall_method(size_value)
                case "Brain maze amb mètode de generació":
                    gen=animation_braid_maze_generate_wall_method(size_value)
                case "Laberint sense solució":
                    gen=animation_unsolvablem_maze(size_value)
            animate_maze_generation(gen)
        else:
            config.with_debug_panel=with_label_value
            match generator_algorithm_value:
                case "Recursive Backtracker":
                    maze=algorithm_recursive_backtracker(size_value)
                case "Algorisme de Prim	":
                    maze=algorithm_prim(size_value)
                case "Binary Tree":
                    maze=algorithm_binary_tree(size_value)
                case "Sidewinder":
                    maze=algorithm_sidewinder(size_value)
                case "Recursive Division":
                    maze=algorithm_recursive_division(size_value)
                case "Algorisme de Wilson":
                    maze=algorithm_wilson(size_value)
                case "Brain maze amb mètode de destrucció":
                    maze=braid_maze_break_wall_method(size_value)
                case "Brain maze amb mètode de generació":
                    maze=braid_maze_generate_wall_method(size_value)
                case "Laberint sense solució":
                    maze=unsolvablem_maze(size_value)
            if colect_info_value:
                is_solved, execution_time, len_explored_node, memory_peak, movement_steps, is_optimal, optimal_path_lenght=collect_data_return_info(maze, solver_algorithm_value)
                if is_solved:
                    lable=f"Temps d'execució: {execution_time} ms\nPic de memòria: {memory_peak} MiB\nCaselles explorades: {len_explored_node} caselles\nLongitud del camí final: {movement_steps} caselles\nÉs òptim?: {"Sí" if bool(is_optimal) else f"No, amb {(1-len_explored_node/optimal_path_lenght)}% de caselles més"}"
                    print(bool(is_optimal))
                else:
                    lable=f"No s'ha trobat la sortida\nTemps d'execució: {execution_time} ms\nPic de memòria: {memory_peak} MiB\nCaselles explorades: {len_explored_node} caselles"
                output_info = ctk.CTkLabel(
                    app,
                    text=lable
                )
                output_info.pack()
                app.update()
            match solver_algorithm_value:
                case "DFS":
                    gen=animation_DFS(maze, config.start_pos, config.exit_pos, config.direction)
                case "BFS":
                    gen=animation_BFS(maze, config.start_pos, config.exit_pos, config.direction)
                case "A*":
                    gen=animation_A_star(maze, config.start_pos, config.exit_pos, config.direction)
            animate_maze_research(gen)

    except ValueError:
        error_output.pack(pady=1)
        
    
from representation.maze_animation import animate_maze_generation, animate_maze_research
from generate.recursive_backtracker import algorithm_recursive_backtracker, animation_recursive_backtracker
from generate.prim_algorithm import algorithm_prim, animation_prim
from generate.binary_tree import algorithm_binary_tree, animation_binary_tree
from generate.sidewinder import algorithm_sidewinder, animation_sidewinder
from generate.recursive_division import algorithm_recursive_division, animation_recursive_division
from generate.wilson_algorithm import algorithm_wilson, animation_wilson
from generate.braid_maze import braid_maze_break_wall_method, braid_maze_generate_wall_method, animation_braid_maze_break_wall_method, animation_braid_maze_generate_wall_method
from generate.unsolvablem_maze import unsolvablem_maze, animation_unsolvablem_maze

from research.DFS import algorithm_DFS, animation_DFS
from research.BFS import algorithm_BFS, animation_BFS
from research.A_star import algorithm_A_star, animation_A_star

from data_collector import collect_data_return_info

import customtkinter as ctk

app = ctk.CTk()
app.title("TdR_Laberint - Maze Generation & Search")
app.geometry("400x600")

#Constants
output_info = ctk.CTkLabel(
    app,
    text="---"
)
error_output = ctk.CTkLabel(
    app,
    text="Error en l'entrada"
)

title = ctk.CTkLabel(
    master=app,
    text="TAULA DE CONTROL",
    font=("Microsoft YaHei", 16, "bold"),
    text_color="#FFFFFF",
    fg_color="#1F6AA5",
    corner_radius=8,
    padx=15,
    pady=8
)
solver_label = ctk.CTkLabel(
    app,
    text="En cas de resolució:"
)
random_seed = ctk.CTkEntry(
    app,
    width=280,
    placeholder_text="Llavor aleatòria (optional)"
)
maze_mode = ctk.CTkOptionMenu(
    app,
    width=280,
    values=["GENERACIÓ", "RESOLUCIÓ"]
)
size = ctk.CTkEntry(
    app,
    width=280,
    placeholder_text="Mida del laberint ( nombre enter entre [5,100] )"
)
animation_type = ctk.CTkOptionMenu(
    app,
    width=280,
    values=["Clic manual", "Automàtic-lent", "Automàtic-mitjà", "Automàtic-ràpid"]
)
generator_algorithm = ctk.CTkOptionMenu(
    app,
    width=280,
    values=["Recursive Backtracker", "Algorisme de Prim	", "Binary Tree", "Sidewinder", "Recursive Division", "Algorisme de Wilson", "Brain maze amb mètode de destrucció", "Brain maze amb mètode de generació", "Laberint sense solució"]
)
solver_algorithm = ctk.CTkOptionMenu(
    app,
    width=280,
    values=["DFS", "BFS", "A*"]
)
with_label = ctk.CTkCheckBox(
    app,
    width=300,
    text="Mostrar les dades de la cerca de la sortida"
)
colect_info = ctk.CTkCheckBox(
    app,
    width=300,
    text="Mostrar les dades de l'execució real"
)

button = ctk.CTkButton(
    app,
    text="Executar",
    command=execut,
    font=("Microsoft YaHei", 12, "bold"),
    corner_radius=8
)


title.pack(padx=20)
maze_mode.pack(pady=10)
random_seed.pack(pady=10)
size.pack(pady=10)
animation_type.pack(pady=10)
generator_algorithm.pack(pady=10)
solver_algorithm.pack(pady=10)
solver_label.pack(pady=0)
with_label.pack(pady=5)
colect_info.pack(pady=10)
button.pack(pady=20)

app.mainloop()
