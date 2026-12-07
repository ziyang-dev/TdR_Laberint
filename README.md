# TdR_Laberint

**A maze generation, pathfinding, benchmarking and visualization project developed as part of a Batxillerat Research Project (Treball de Recerca).**

---

## About

TdR_Laberint is a Python-based project developed as a complementary software component of a Batxillerat Research Project (TdR).

The research focuses on studying and comparing different pathfinding algorithms, particularly:

- **Breadth-First Search (BFS)**
- **Depth-First Search (DFS)**
- **A* Search Algorithm**

The objective is to investigate their behaviour and performance under different maze configurations and experimental conditions, examining aspects such as execution time and algorithmic performance.

This repository contains the software developed to implement, execute, collect data from, analyse and visualize these experiments.

It is primarily intended for research and educational purposes.

## Features

The project is divided into several independent modules, each responsible for a different part of the experimental workflow.

### 1. Pathfinding Algorithms
Implementations of different maze-solving algorithms, including BFS, DFS and A*.

### 2. Maze Generation
Algorithms for generating mazes with different configurations, providing environments for testing and comparing pathfinding methods.

### 3. Maze Exploration and Visualization
Tools for executing and visualizing maze-solving processes, allowing users to observe how different algorithms explore a maze and find paths.

### 4. Data Collection and Management
Modules responsible for collecting experimental results and managing the associated data.

The repository also includes a data storage directory. It does not necessarily contain pre-populated experimental datasets; users can generate and store their own data through the project.

### 5. Statistical Analysis
Tools for analysing experimental results, including outlier detection and other data-processing operations.

### 6. Chart Generation
A chart management module for generating graphical representations of experimental data and facilitating comparisons between algorithms.

### 7. Graphical Application
A small graphical application that integrates selected project components into a more accessible interface.

The application focuses primarily on maze generation, maze exploration and visualization.

**Note:** The graphical application does not include every feature available in the repository. Some research-oriented modules, particularly those related to data analysis and experimental processing, remain available only through the Python source code.

## Repository Structure

The repository is organized into several directories and Python modules:

```text
TdR_Laberint/
│
├── data store/          # Data storage
├── generate/            # Maze generation
├── representation/      # Visualization and representation
├── research/            # Research-related modules
│
├── app.py               # Graphical application
├── main.py              # Main execution module
├── config.py            # Project configuration
├── data_collector.py    # Experimental data collection
├── data_manager.py      # Data management
├── chart manager.py     # Chart generation and management
├── runs info_safety.py  # Run information and data validation
│
├── TdR Laberint.exe     # Compiled Windows application
├── LICENSE.md           # MIT License
└── README.md
```

The project structure may evolve as development continues.

## Running the Application

### Option 1: Windows Executable

A precompiled Windows executable is included in the repository:

`TdR Laberint.exe`

It provides access to a selection of the project's functionality without requiring a separate Python installation.

**Windows Security Warning**

When launching the executable, Windows SmartScreen may display a warning stating that Windows protected your PC.

This can happen because the executable is not digitally signed with a verified publisher certificate.

The executable is provided by the project author, but it has not undergone independent security verification. If you have concerns about its integrity or safety, you can inspect and run the open-source Python code instead.

### Option 2: Run from Source

The Python source code is publicly available in this repository.

The main graphical application can be launched using:

```bash
python app.py
```

You can also inspect and execute the individual Python modules to access functionality that is not integrated into the compiled application.

Depending on your environment, you may need to install the Python dependencies required by the project.

## Research Context

This software was developed to support the practical component of a Batxillerat Research Project (Treball de Recerca).

The research investigates the behaviour and performance of different pathfinding algorithms in maze-solving scenarios.

The software provides the tools necessary to:

- Generate different maze configurations.
- Execute multiple pathfinding algorithms.
- Visualize their exploration processes.
- Collect experimental results.
- Analyse execution performance.
- Identify potential outliers in collected data.
- Generate charts for comparing experimental results.

The repository therefore contains more than the functionality exposed through the graphical application. It also includes supporting tools developed specifically for the experimental and analytical stages of the research.

## Development Status

This project was developed primarily for academic research purposes.

Although the graphical application provides a simplified way to interact with some of its features, not all implemented modules have been integrated into the executable.

The complete source code is available in this repository.

Some components may require additional configuration or direct execution through Python.

## License

This project is distributed under the **MIT License**.

See [LICENSE.md](LICENSE.md) for the full license text.

---

*Developed as part of a Batxillerat Research Project (Treball de Recerca).*