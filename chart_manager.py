import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from matplotlib.cbook import boxplot_stats
from pathlib import Path
import numpy as np
import config
from statsmodels.nonparametric.smoothers_lowess import lowess
from data_manager import load_determined_run_info, load_maze, divide_by_category
import csv

def int_or_float(valor):
    num = float(valor)
    return int(num) if num.is_integer() else num


def mean_dict_inplace(data_dict):  #dict_type={"key":[folat_list]}
    for key,values in data_dict.items():
        if isinstance(values[0], list):
            data_dict[key] = [int_or_float(n) for n in np.mean(values, axis=0)]
        else:
            data_dict[key] = int_or_float(np.mean(values))

def draw_grid(ax):
    ax.grid(axis='both', linestyle='-.', alpha=0.3)


def chart_1gen1sol1size1info_runs(runs_id_list, info_type,  *, lst):
    filename, title=lst
    r_info=[]
    runs_id_list = sorted(runs_id_list)
    for run_id in runs_id_list:
        r_info.append(float(load_determined_run_info(run_id,info_type)))

    x = np.arange(len(runs_id_list))
    fig, ax = plt.subplots()


    ax.set_xlabel(f"Vegades d'execució: {len(runs_id_list)} vegada/es")
    ax.set_ylabel(f"{config.runs_label[info_type]} ({config.runs_unit_label[info_type]})")
    ax.set_title(title)
    ax.set_xticks(x)
    ax.set_xticklabels("", rotation=45, ha="right")
    ax.set_ylim(bottom=0, top=max(r_info)*1.1)

    mean_value=np.mean(r_info)
    ax.axhline(y=mean_value,color="r", linestyle="--", linewidth=1.5, label=f"Mitjana: {mean_value:.5f} {config.runs_unit_label[info_type]}")

    ax.plot(x,r_info)
    
    draw_grid(ax)
    ax.legend()
    plt.tight_layout()
    save_dict_to_csv(["Run_ID", info_type], dict(zip(runs_id_list, r_info)), "run_id", filename, extra=f"Mean_value: {mean_value}, Collection time: {len(runs_id_list)} runs.")
    save_fig_and_close(fig, "run_id", filename)
    plt.show()

def chart_1gen1sol1size1info_maze(runs_id_list, info_type,  *, lst):
    filename, title=lst
    maze_dict=divide_by_category(runs_id_list,"maze_id",info_type)
    mean_dict_inplace(maze_dict)

    m_info=list(maze_dict.values())

    x = np.arange(len(maze_dict))

    fig, ax = plt.subplots()


    ax.set_xlabel(f"Nombre de laberints: {len(maze_dict)} laberint/s ({len(runs_id_list)} runs)")
    ax.set_ylabel(f"{config.runs_label[info_type]} ({config.runs_unit_label[info_type]})")
    ax.set_title(title)
    ax.set_xticks(x)
    ax.set_xticklabels("", rotation=45, ha="right")
    ax.set_ylim(bottom=0, top=max(m_info)*1.1)

    mean_value=np.mean(m_info)
    ax.axhline(y=mean_value,color="r", linestyle="--", linewidth=1.5, label=f"Mitjana: {mean_value:.5f} {config.runs_unit_label[info_type]}")

    ax.plot(x,m_info)

    draw_grid(ax)
    ax.legend()
    plt.tight_layout()
    save_dict_to_csv(["Maze_id", "Value"], maze_dict, "maze_id", filename, extra=f"Mean_value: {mean_value}, Collection time: {len(runs_id_list)} runs.")
    save_fig_and_close(fig, "maze_id", filename)
    plt.show()

def chart_1gen3sol1size1info_maze(runs_id_list, info_type,  *, lst):
    filename, title=lst
    maze_dict=divide_by_category(runs_id_list,"solver_algorithm","run_id")
    for key,valor in maze_dict.items():
        maze_dict[key]=divide_by_category(valor,"maze_id",info_type)
        mean_dict_inplace(maze_dict[key])


    maze_ids = sorted(maze_dict["DFS"].keys())
    DFS_info = [maze_dict["DFS"][maze_id] for maze_id in maze_ids]
    BFS_info = [maze_dict["BFS"][maze_id] for maze_id in maze_ids]
    A_star_info = [maze_dict["A_star"][maze_id] for maze_id in maze_ids]

    x = np.arange(len(DFS_info))

    fig, ax = plt.subplots()


    ax.set_xlabel(f"Nombre de laberints: {len(DFS_info)} laberint/s ({len(runs_id_list)} runs)")
    ax.set_ylabel(f"{config.runs_label[info_type]} ({config.runs_unit_label[info_type]})")
    ax.set_title(title)
    ax.set_xticks(x)
    ax.set_xticklabels("", rotation=45, ha="right")
    ax.set_ylim(bottom=0, top=max(max(DFS_info),max(BFS_info),max(A_star_info))*1.1)
    mean_DFS=np.mean(DFS_info)
    mean_BFS=np.mean(BFS_info)
    mean_A_star=np.mean(A_star_info)
    ax.axhline(y=mean_DFS,color="C0", linestyle="--", linewidth=1.5, label=f"Mitjana: {mean_DFS:.5f} {config.runs_unit_label[info_type]}")
    ax.axhline(y=mean_BFS,color="C1", linestyle="--", linewidth=1.5, label=f"Mitjana: {mean_BFS:.5f} {config.runs_unit_label[info_type]}")
    ax.axhline(y=mean_A_star,color="C2", linestyle="--", linewidth=1.5, label=f"Mitjana: {mean_A_star:.5f} {config.runs_unit_label[info_type]}")

    ax.plot(x,DFS_info,color="C0",label="DFS")
    ax.plot(x,BFS_info,color="C1",label="BFS")
    ax.plot(x,A_star_info,color="C2",label="A_star")

    draw_grid(ax)
    ax.legend()
    plt.tight_layout()
    result_dict=merge_dict(maze_dict["DFS"], maze_dict["BFS"], maze_dict["A_star"])
    save_dict_to_csv(["Maze_ID", f"DFS-{info_type}", f"BFSs-{info_type}", f"A_star-{info_type}"], result_dict, "3_sol", filename,
                      extra=f"DFS-mean_value: {mean_DFS}, BFS-mean_value: {mean_BFS}, A_star-mean_value: {mean_A_star}, Collection time: {len(runs_id_list)} runs.")
    save_fig_and_close(fig, "3_sol", filename)
    plt.show()

def chart_1gen3sol1size1info_box(runs_id_list, info_type,  *, lst):
    filename, title=lst
    maze_dict=divide_by_category(runs_id_list,"solver_algorithm","run_id")
    for key,valor in maze_dict.items():
        maze_dict[key]=divide_by_category(valor,"maze_id",info_type)
        mean_dict_inplace(maze_dict[key])


    DFS_info=list(maze_dict["DFS"].values())
    BFS_info=list(maze_dict["BFS"].values())
    A_star_info=list(maze_dict["A_star"].values())

    x = np.arange(len(maze_dict))

    fig, ax = plt.subplots()


    ax.set_xlabel(f"Algorismes de cerca ({len(runs_id_list)} runs)")
    ax.set_ylabel(f"{config.runs_label[info_type]} ({config.runs_unit_label[info_type]})")
    ax.set_title(title)
    ax.set_ylim(bottom=0, top=max(max(DFS_info),max(BFS_info),max(A_star_info))*1.1)

    ax.boxplot(DFS_info, vert=True, patch_artist=True, positions=[0],
            boxprops=dict(facecolor=mcolors.to_rgba('C0', alpha=0.25), color='C0'),
            medianprops=dict(color='r', linewidth=2))
    ax.boxplot(BFS_info, vert=True, patch_artist=True, positions=[1],
            boxprops=dict(facecolor=mcolors.to_rgba('C1', alpha=0.25), color='C1'),
            medianprops=dict(color='r', linewidth=2))
    ax.boxplot(A_star_info, vert=True, patch_artist=True, positions=[2],
            boxprops=dict(facecolor=mcolors.to_rgba('C2', alpha=0.25), color='C2'),
            medianprops=dict(color='r', linewidth=2))

    ax.set_xticks(x)
    ax.set_xticklabels(["DFS","BFS","A_star"], rotation=45, ha="right")

    draw_grid(ax)
    plt.tight_layout()
    result_dict=merge_dict(boxplot_stats(DFS_info)[0], boxplot_stats(BFS_info)[0], boxplot_stats(A_star_info)[0])
    save_dict_to_csv(["Info_type", f"DFS-{info_type}", f"BFSs-{info_type}", f"A_star-{info_type}"], result_dict, "box", filename,  extra=f"Collection time: {len(runs_id_list)} runs.")
    save_fig_and_close(fig, "box", filename)
    plt.show()

def chart_9gen3sol1size1info_heap(runs_id_list, info_type,  *, lst):
    filename, title=lst
    maze_dict=divide_by_category(runs_id_list,"solver_algorithm","run_id")
    for key,valor in maze_dict.items():
        maze_dict[key]=divide_by_category(valor,"maze_category",info_type)
        mean_dict_inplace(maze_dict[key])

    categories = [config.maze_category[str(i)][1] for i in range(1, 10)]

    solvers = ["DFS", "BFS", "A_star"]

    info_list = [[maze_dict[solver][category] for category in categories] for solver in solvers]

    n=len(info_list[0])
    for i in range(1,len(info_list)):
        if n!=len(info_list[i]):
            raise Exception ("There is not the same category runs for all solver, chart_9gen3sol1size1info_heap")

    fig, ax = plt.subplots()


    ax.set_xlabel(f"Algorismes de generació de laberints ({len(runs_id_list)} runs)")
    ax.set_ylabel("Algorismes de cerca")
    ax.set_title(title)

    custom_cmap = mcolors.LinearSegmentedColormap.from_list(
    "red_yellow_green",
    ["#1A9641", "#F7F793", "#D7191C"],
    N=256
    )

    heatmap = ax.imshow(info_list, cmap=custom_cmap, aspect="auto")
        
    x_ticks_label = [config.generator_algorithm_label[category] for category in categories]
    ax.set_xticks(range(len(info_list[0])))
    ax.set_xticklabels(x_ticks_label,  rotation=45, ha="right")
    ax.set_yticks(range(len(info_list)))
    ax.set_yticklabels(["DFS", "BFS", "A_star"])

    threshold=(max(max(row) for row in info_list)+min(min(row) for row in info_list))/2
    
    for i in range(len(info_list)):
        for j in range(len(info_list[0])):
            val = info_list[i][j]
            text_label = f"{val:.3g}" 
            text_color = "k" #"w" if info_list[i][j] < threshold else "k"
            ax.text(
                j, i,
                text_label,
                ha="center",
                va="center",
                color=text_color
                )

    fig.colorbar(heatmap, ax=ax).set_label(f"{config.runs_label[info_type]} ({config.runs_unit_label[info_type]})")
    plt.tight_layout()
    result_dict=merge_dict(maze_dict["DFS"], maze_dict["BFS"], maze_dict["A_star"])
    save_dict_to_csv(["Maze_ID", f"DFS-{info_type}", f"BFSs-{info_type}", f"A_star-{info_type}"], result_dict, "heap", filename,  extra=f"Collection time: {len(runs_id_list)} runs.")
    save_fig_and_close(fig, "heap", filename)
    plt.show()

def chart_9gen1sol1size1info_bar(runs_id_list, info_type, *, lst):
    filename, title=lst
    maze_dict=divide_by_category(runs_id_list,"maze_category",info_type)
    mean_dict_inplace(maze_dict)

    categories = [config.maze_category[str(i)][1] for i in range(1, 10) ]

    info_list = [maze_dict[category] for category in categories]
  
    fig, ax = plt.subplots()


    ax.set_xlabel(f"Algorismes de generació de laberints ({len(runs_id_list)} runs)")
    ax.set_ylabel(f"{config.runs_label[info_type]} ({config.runs_unit_label[info_type]})")
    ax.set_title(title)

    x = np.arange(len(info_list))
    x_ticks_label = [config.generator_algorithm_label[category] for category in categories]

    ax.bar(x, info_list)

    ax.set_xticks(x)
    ax.set_xticklabels(x_ticks_label,  rotation=45, ha="right")

    draw_grid(ax)
    plt.tight_layout()
    save_dict_to_csv(["Maze_category", str(info_type)], maze_dict, "bar", filename,  extra=f"Collection time: {len(runs_id_list)} runs.")
    save_fig_and_close(fig, "bar", filename)
    plt.show()

def chart_1gen1sol1size1info_optim_pie(runs_id_list,  *, lst):
    filename, title=lst
    maze_dict={}

    mean_list=[0,0]
    
    for run_id in runs_id_list:
        is_optimal,path_len,maze_id=load_determined_run_info(run_id,"is_optimal","movement_steps","maze_id")
        if int(is_optimal):
            maze_dict[-1]=maze_dict.setdefault(-1, 0) + 1
        else:
            path_len=int(path_len)
            _, optimal_path_len=load_maze(maze_id)
            mean_list[0] += (path_len/optimal_path_len-1)*100
            mean_list[1] += 1
            percert=int((path_len/optimal_path_len-1)*10)*10
            maze_dict[percert]=maze_dict.setdefault(percert, 0) + 1

    items = sorted(maze_dict.items())
    keys = [key for key, _ in items]
    values = [value for _, value in items]

    labels=[]
    for key in keys:
        if key==-1:
            result="Òptim"
        else:
            result=f"{key}%-{key+10}% més"
        labels.append(result)

    explode= [0 for _ in keys]
    if keys[0]==-1:
        explode[0]=0.05
  
    fig, ax = plt.subplots()

    ax.set_title(title)
    
    ax.pie(
        values, 
        explode=explode, 
        labels=labels, 
        autopct='%1.1f%%', 
        startangle=90
    )

    if -1 in maze_dict:
        info_text = f"{(1-maze_dict[-1]/len(runs_id_list))*100}% de camins no òptims"
    else:
        info_text = f"100% de camins no òptims"
    if mean_list[1]!=0:
        mean=int(mean_list[0]/mean_list[1]*100)/100
    else:
        mean="---"
    info_text+=f"\namb una mitjana de {mean}% més \nde caselles ({len(runs_id_list)} runs)"
    empty_square = ax.plot([], [], label=info_text, color='none')[0]
    ax.legend(
        handles=[empty_square], 
        loc='best',
        frameon=True,
        facecolor='white',
        edgecolor='#CCCCCC',
        fontsize=9
    )

    plt.tight_layout() 
    result_dict={}
    save_dict_to_csv(["n%-n+10%", "numbers"],maze_dict, "pie", filename, extra=info_text)
    save_fig_and_close(fig, "pie", filename)
    plt.show()

def chart_1gen1sol1size2info_ver_time(runs_id_list,  *, lst):
    filename, title=lst
    maze_dict=divide_by_category(runs_id_list,"maze_id","vertices_explored","execution_time")
    mean_dict_inplace(maze_dict)

    vertices_explored_list=[]
    execution_time_list=[]
    for value in maze_dict.values():
        vertices_explored_list.append(value[0])
        execution_time_list.append(value[1])

    fig, ax = plt.subplots()


    ax.set_xlabel(f"Caselles explorades (casella/es) ({len(runs_id_list)} runs)")
    ax.set_ylabel(f"Temps d'execució (ms)")
    ax.set_title(title)
    ax.set_ylim(bottom=0, top=max(execution_time_list)*1.1)

    result = lowess(execution_time_list, vertices_explored_list, frac=0.6)

    x_smooth = result[:, 0]
    y_smooth = result[:, 1]

    ax.scatter(vertices_explored_list, execution_time_list)
    ax.plot(x_smooth, y_smooth)

    draw_grid(ax)
    plt.tight_layout()
    save_dict_to_csv(["Maze_ID", "vertices_explored", "execution_time"], maze_dict, "ver_time", filename,  extra=f"Collection time: {len(runs_id_list)} runs.")
    save_fig_and_close(fig, "ver_time", filename)
    plt.show()

def chart_1gen3sol1size2info_ver_time(runs_id_list, *, lst):
    filename, title=lst

    maze_dict=divide_by_category(runs_id_list,"solver_algorithm","run_id")
    for key,valor in maze_dict.items():
        maze_dict[key]=divide_by_category(valor,"maze_id","vertices_explored","execution_time")
        mean_dict_inplace(maze_dict[key])

    vertices_explored_list = {}
    execution_time_list = {}

    for solver in ["DFS", "BFS", "A_star"]:
        vertices_explored_list[solver] = []
        execution_time_list[solver] = []

        for value in maze_dict[solver].values():
            vertices_explored_list[solver].append(value[0])
            execution_time_list[solver].append(value[1])

    fig, ax = plt.subplots()

    ax.set_xlabel(f"Caselles explorades (casella/es) ({len(runs_id_list)} runs)")
    ax.set_ylabel("Temps d'execució (ms)")
    ax.set_title(title)

    ax.set_ylim(
        bottom=0,
        top=max(
            max(execution_time_list["DFS"]),
            max(execution_time_list["BFS"]),
            max(execution_time_list["A_star"])
        ) * 1.1
    )

    for solver, color in zip(["DFS", "BFS", "A_star"], ["C0", "C1", "C2"]):

        result = lowess(
            execution_time_list[solver],
            vertices_explored_list[solver],
            frac=0.6
        )

        x_smooth = result[:, 0]
        y_smooth = result[:, 1]

        ax.scatter(
            vertices_explored_list[solver],
            execution_time_list[solver],
            color=color,
            label=solver
        )

        ax.plot(
            x_smooth,
            y_smooth,
            color=color
        )

    draw_grid(ax)
    ax.legend()

    plt.tight_layout()

    result_dict = merge_dict(
        maze_dict["DFS"],
        maze_dict["BFS"],
        maze_dict["A_star"]
    )

    save_dict_to_csv(
        ["Maze_ID",
         "DFS-vertices_explored", "DFS-execution_time",
         "BFS-vertices_explored", "BFS-execution_time",
         "A_star-vertices_explored", "A_star-execution_time"],
        result_dict,
        "3ver_time",
        filename,
        extra=f"Collection time: {len(runs_id_list)} runs."
    )

    save_fig_and_close(fig, "3ver_time", filename)
    plt.show()

def chart_1gen3sol5size1info_oldV(runs_id_list, info_type, *, title):
    raise Exception ("This is just a old version, you shouldn't use it :)")
    maze_dict=divide_by_category(runs_id_list,"solver_algorithm","run_id")
    for key,valor in maze_dict.items():
        maze_dict[key]=divide_by_category(valor,"maze_id","maze_size",info_type)
        mean_dict_inplace(maze_dict[key])

    fig, ax = plt.subplots()

    ax.set_xlabel(f"{config.runs_label['maze_size']} ({config.runs_unit_label['maze_size']}) ({len(runs_id_list)} runs)")
    ax.set_ylabel(f"{config.runs_label[info_type]} ({config.runs_unit_label[info_type]})")
    ax.set_title(title)

    top_limit=0
    for sol_key, sol_dict in maze_dict.items():
        maze_size_list=[]
        info_list=[]

        for value in sol_dict.values():
            maze_size_list.append((config.maze_size_int[config.maze_size[str(value[0])]]*2+1)**1)
            info_list.append(value[1])

        if max(info_list)>top_limit: top_limit=max(info_list)

        result = lowess(info_list, maze_size_list, frac=0.2)

        x_smooth = result[:, 0]
        y_smooth = result[:, 1]

        match sol_key:
            case "DFS":
                color='C0'
            case "BFS":
                color='C2'
            case "A_star":
                color='C3'

        ax.scatter(maze_size_list, info_list,color=color)
        ax.plot(x_smooth, y_smooth, color=color,label=sol_key)


    ax.set_ylim(bottom=0, top=top_limit*1.1)

    draw_grid(ax)
    ax.legend()
    plt.tight_layout()
    plt.show()

def chart_1gen3sol5size1info(runs_id_list, info_type, *, lst):
    filename, title=lst
    maze_dict=divide_by_category(runs_id_list,"solver_algorithm","run_id")
    for key,valor in maze_dict.items():
        maze_dict[key]=divide_by_category(valor,"maze_id","maze_size",info_type)
        mean_dict_inplace(maze_dict[key])

    fig, ax = plt.subplots()

    ax.set_xlabel(f"{config.runs_label['maze_size']} ({config.runs_unit_label['maze_size']}) ({len(runs_id_list)} runs)")
    ax.set_ylabel(f"{config.runs_label[info_type]} ({config.runs_unit_label[info_type]})")
    ax.set_title(title)

    top_limit=0
    for sol_key, sol_dict in maze_dict.items():
        maze_size_list=[]
        info_list=[]

        mean_dict={}
        
        for value in sol_dict.values():
            m_size=(config.maze_size_int[config.maze_size[str(value[0])]]*2+1)
            maze_size_list.append(m_size)
            info_list.append(value[1])
            mean_dict.setdefault(m_size, []).append(value[1])
        
        mean_dict_inplace(mean_dict)


        if max(info_list)>top_limit: top_limit=max(info_list)

        x_smooth = []
        y_smooth = []

        for key in sorted(mean_dict):
            x_smooth.append(key)
            y_smooth.append(mean_dict[key])
                    
        match sol_key:
            case "DFS":
                color='C0'
            case "BFS":
                color='C2'
            case "A_star":
                color='C3'

        ax.scatter(maze_size_list, info_list,color=color)
        ax.scatter(x_smooth, y_smooth,color=color, marker='x')
        ax.plot(x_smooth, y_smooth, color=color,label=sol_key)


    ax.set_ylim(bottom=0, top=top_limit*1.1)

    draw_grid(ax)
    ax.legend()
    plt.tight_layout()
    result_dict=merge_dict(maze_dict["DFS"], maze_dict["BFS"], maze_dict["A_star"])
    save_dict_to_csv(["Maze_ID", f"DFS-[size, {info_type}]", f"BFSs-[size, {info_type}]", f"A_star-[size, {info_type}]"], result_dict, "5_size", filename,  extra=f"Collection time: {len(runs_id_list)} runs.")
    save_fig_and_close(fig, "5_size", filename)
    plt.show()


'''from data_manager import load_run_id
ril=[]
for i in range(1,6):
    ril.extend(load_run_id(is_outlier="S", maze_size=str(i)))
chart_1gen3sol5size1info(ril,"execution_time")'''
#run_id,experiment_id,maze_id,solver_algorithm,is_solved,execution_time,vertices_explored,movement_steps,is_optimal,memory_peak,maze_category,maze_size,is_outlier


def merge_dict(*dicts): #combinate and check 2 dict to 1
    keys = dicts[0].keys()
    if any(d.keys() != keys for d in dicts[1:]):
        raise ValueError("Different keys between dictionaries")
    
    result= {}
    for d in dicts:
        for k, v in d.items():
            result.setdefault(k,[]).append(v)
    return result

def save_dict_to_csv(row, data, chart_type, filename, *, extra=None): #save give dict info to csv
    if config.save_chart_info_and_image==False: return
    with open(f"{chart_info_to_folder(chart_type, "info")}/{filename}.csv", "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)
        writer.writerow(row)
        for key, value in data.items():
            writer.writerow([key] + (value if isinstance(value, list) else [value]))
        if extra != None: writer.writerow([extra])

def save_fig_and_close(fig, chart_type, filename):  #save a chart as png and close the figure
    if config.save_chart_info_and_image==True:
        fig.set_size_inches(16, 10)
        fig.savefig(f"{chart_info_to_folder(chart_type, "image")}/{filename}.png", dpi=300, bbox_inches="tight")
    if config.close_chart_fig:
        plt.close(fig)

def chart_info_to_folder(chart_type, info_type):  #create and return folder
    if chart_type not in config.dict_chart_type.keys() or info_type not in ["image", "info"]:
        raise Exception("Unkow index")
    folder=Path(f"{config.chart_info_path}/{chart_type}/{info_type}")
    folder.mkdir(parents=True, exist_ok=True)
    return folder

def translate_title(chart_type, *, info=None, gen=None, sol=None, size=None, extra=None):
    r_gen= "" if gen ==None else config.dict_chart_gen[gen]
    r_sol= "" if sol ==None else config.dict_chart_sol[sol]
    r_size= "" if size ==None else config.dict_chart_size[size]
    r_extra= "" if extra ==None else f" ({extra})"
    if config.dict_chart_type_types[chart_type]=="info":
        if info ==None:
            raise TypeError("translate_title() missing 1 required positional argument: 'info'")
        r_info= config.dict_chart_info_de[info]
        title=f"{config.dict_chart_type[chart_type]}{r_info}{r_gen}{r_sol}{r_size}{r_extra}."
    elif config.dict_chart_type_types[chart_type]=="no info":
        title=f"{config.dict_chart_type[chart_type]}{r_gen}{r_sol}{r_size}{r_extra}."
    elif config.dict_chart_type_types[chart_type]=="en":
        if info ==None:
            raise TypeError("translate_title() missing 1 required positional argument: 'info'")
        r_info= config.dict_chart_info_en[info]
        title=f"{config.dict_chart_type[chart_type]}{r_gen}{r_sol}{r_size}{r_extra}."
    f_info= "" if info ==None else f"-{info}"
    f_gen= "" if gen ==None else f"-{gen}"
    f_sol= "" if sol ==None else f"-{sol}"
    f_size= "" if size ==None else f"-{size}"
    f_extra= "" if extra ==None else f"--{extra}"
    filename=f"{chart_type}{f_info}{f_gen}{f_sol}{f_size}{f_extra}"
    return[filename, title]