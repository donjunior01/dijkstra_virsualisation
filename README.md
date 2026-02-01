# Dijkstra's Shortest Path Algorithm - Interactive GUI Application

An interactive desktop application for visualizing Dijkstra's shortest path algorithm. Click directly on graph nodes to select source and destination, then find the shortest path with a button click!

![Dijkstra Visualization](https://img.shields.io/badge/Python-3.7+-blue.svg)
![GUI](https://img.shields.io/badge/GUI-Tkinter-green.svg)
![Algorithm](https://img.shields.io/badge/Algorithm-Dijkstra-orange.svg)

## 🎯 Features

- **Interactive GUI**: Full desktop application with point-and-click interface
- **Click-to-Select Nodes**: Click directly on nodes in the graph to select source and destination
- **Real-time Graph Generation**: Create random connected graphs with customizable parameters
- **Visual Path Highlighting**: Color-coded visualization showing:
  - 🟢 Source node (green)
  - 🩷 Destination node (pink)
  - 🟠 Shortest path nodes (orange)
  - 🟡 Visited nodes (light yellow)
  - 🔵 Unvisited nodes (light blue)
  - 🔴 Shortest path edges (thick red lines)
- **One-Click Path Finding**: Find shortest path with a single button press
- **Complete Results Display**: Shows path details, total distance, and algorithm execution
- **Customizable Parameters**: Adjust node count, edge density, and weight ranges

## 🚀 Quick Start

1. **Clone the repository**:
```bash
git clone https://github.com/donjunior01/dijkstra_virsualisation.git
cd dijkstra_virsualisation
```

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

3. **Run the application**:
```bash
python dijkstra_gui_app.py
```

## 📋 Requirements

- Python 3.7+
- NetworkX 3.0+
- Matplotlib 3.5.0+
- Tkinter (usually included with Python)

## Installation

1. **Install Python** (if not already installed):
   - Download from [python.org](https://www.python.org/downloads/)
   - Or install from Microsoft Store on Windows
   - Verify installation: `python --version` or `py --version`

2. **Install required dependencies**:
```bash
pip install -r requirements.txt
```

## 🎮 Usage

### Launch the GUI Application

**Option 1: Direct launch**
```bash
python dijkstra_gui_app.py
```

**Option 2: Using launcher (recommended)**
```bash
python run_gui_app.py
```

**Option 3: Windows batch file**
```bash
run_gui.bat
```

### How to Use the Application

1. **Generate a Graph**:
   - Set number of nodes (5-20)
   - Adjust edge density slider (0.2-0.8)
   - Configure weight range (min/max values)
   - Click "Generate New Graph"

2. **Select Source and Destination**:
   - Click any node to select as **source** (turns green)
   - Click another node to select as **destination** (turns pink)
   - Click nodes again to deselect or change selection
   - Use "Clear Selection" to reset

3. **Find Shortest Path**:
   - Click "Find Shortest Path" button (enabled when both nodes selected)
   - View the highlighted shortest path in orange/red
   - See total distance and path details in the results panel
   - Visited nodes during algorithm execution shown in light yellow

4. **Explore Different Paths**:
   - Click different nodes to try new source/destination combinations
   - Generate new graphs with different parameters
   - Observe how the algorithm visits nodes during execution

## 🖥️ GUI Interface

### Left Panel - Controls
- **Graph Generation**: Configure node count, edge density, and weight ranges
- **Node Selection**: Shows currently selected source and destination nodes
- **Algorithm**: Find shortest path button (enabled when both nodes selected)
- **Results**: Displays shortest path details and total distance
- **Legend**: Color coding explanation for easy reference

### Right Panel - Graph Display
- **Interactive Graph**: Click directly on nodes to select them
- **Visual Feedback**: Colors indicate node states and shortest path
- **Edge Labels**: All edge weights clearly displayed
- **Real-time Updates**: Graph redraws immediately with each interaction

### Status Bar
- Shows current application state and provides guidance
- Displays operation results and next step instructions

## 📁 Project Files

- `dijkstra_gui_app.py` - Main interactive GUI application
- `run_gui_app.py` - Application launcher with dependency checking
- `run_gui.bat` - Windows batch file for easy launching
- `requirements.txt` - Python dependencies list
- `README.md` - This documentation file

## 🔧 Algorithm Details

The application implements Dijkstra's shortest path algorithm:

1. **Initialization**: Set source distance to 0, all others to infinity
2. **Priority Queue**: Use a min-heap to process the closest unvisited node
3. **Relaxation**: Update distances to neighbors if a shorter path is found
4. **Path Reconstruction**: Trace back from destination using predecessors
5. **Visualization**: Track visited nodes for educational display

**Time Complexity**: O((V + E) log V) using binary heap
**Space Complexity**: O(V) for distances and predecessors

## 💻 Technical Implementation

- **GUI Framework**: Tkinter for native cross-platform interface
- **Graph Visualization**: Matplotlib with interactive canvas
- **Graph Structure**: NetworkX for efficient graph operations
- **Algorithm**: Classic Dijkstra implementation with priority queue
- **Event Handling**: Mouse click detection for node selection
- **Real-time Updates**: Dynamic graph redrawing with color coding

## 🐛 Troubleshooting

**Application won't start:**
- Check Python installation: `py --version`
- Install dependencies: `py -m pip install -r requirements.txt`
- Try: `py run_gui_app.py`

**Nodes hard to click:**
- Click directly on the node circles
- Try clicking slightly inside the node boundary

**"No path found" message:**
- Graph might be disconnected (rare)
- Try generating a new graph
- Increase edge density setting

## 📸 Screenshots

### Main Interface
The application features an intuitive GUI with:
- Interactive graph visualization on the right
- Control panel with settings on the left
- Real-time feedback and results display

### Color-Coded Visualization
- 🟢 **Green**: Source node
- 🩷 **Pink**: Destination node
- 🟠 **Orange**: Shortest path nodes
- 🟡 **Light Yellow**: Visited nodes during search
- 🔵 **Light Blue**: Unvisited nodes
- 🔴 **Red Lines**: Shortest path edges

## 🎓 Educational Use

Perfect for:
- Learning Dijkstra's algorithm visually
- Understanding graph theory concepts
- Interactive algorithm demonstrations
- Computer science education