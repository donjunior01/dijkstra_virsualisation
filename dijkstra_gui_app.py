import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import networkx as nx
import random
import heapq
from typing import List, Tuple, Dict, Optional, Set
import threading


class DijkstraGUIApp:
    """
    Interactive GUI application for Dijkstra's shortest path algorithm.
    """
    
    def __init__(self, root):
        """Initialize the GUI application."""
        self.root = root
        self.root.title("Dijkstra's Shortest Path Algorithm - Interactive GUI")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f0f0f0')
        
        # Graph data
        self.graph = None
        self.pos = None
        self.selected_source = None
        self.selected_destination = None
        self.shortest_path = None
        self.path_distance = None
        self.visited_nodes = None
        
        # GUI components
        self.figure = None
        self.canvas = None
        self.ax = None
        
        # Colors
        self.colors = {
            'default_node': '#87CEEB',      # Light blue
            'visited_node': '#FFFFE0',      # Light yellow
            'source_node': '#90EE90',       # Light green
            'destination_node': '#FFB6C1',  # Light pink
            'path_node': '#FFA500',         # Orange
            'selected_node': '#FF6347',     # Tomato
            'default_edge': '#808080',      # Gray
            'path_edge': '#FF0000'          # Red
        }
        
        self.setup_gui()
        
    def setup_gui(self):
        """Set up the GUI layout."""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Control panel (left side)
        self.setup_control_panel(main_frame)
        
        # Graph display (right side)
        self.setup_graph_display(main_frame)
        
        # Status bar
        self.setup_status_bar(main_frame)
        
    def setup_control_panel(self, parent):
        """Set up the control panel with buttons and options."""
        control_frame = ttk.LabelFrame(parent, text="Controls", padding="10")
        control_frame.grid(row=0, column=0, rowspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))
        
        # Graph generation section
        gen_frame = ttk.LabelFrame(control_frame, text="Graph Generation", padding="5")
        gen_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Number of nodes
        ttk.Label(gen_frame, text="Number of nodes:").pack(anchor=tk.W)
        self.nodes_var = tk.StringVar(value="10")
        nodes_spinbox = ttk.Spinbox(gen_frame, from_=5, to=20, textvariable=self.nodes_var, width=10)
        nodes_spinbox.pack(anchor=tk.W, pady=(0, 5))
        
        # Edge density
        ttk.Label(gen_frame, text="Edge density:").pack(anchor=tk.W)
        self.density_var = tk.DoubleVar(value=0.4)
        density_scale = ttk.Scale(gen_frame, from_=0.2, to=0.8, variable=self.density_var, orient=tk.HORIZONTAL)
        density_scale.pack(fill=tk.X, pady=(0, 5))
        
        # Weight range
        ttk.Label(gen_frame, text="Weight range:").pack(anchor=tk.W)
        weight_frame = ttk.Frame(gen_frame)
        weight_frame.pack(fill=tk.X, pady=(0, 5))
        
        ttk.Label(weight_frame, text="Min:").pack(side=tk.LEFT)
        self.min_weight_var = tk.StringVar(value="1")
        ttk.Spinbox(weight_frame, from_=1, to=10, textvariable=self.min_weight_var, width=5).pack(side=tk.LEFT, padx=(5, 10))
        
        ttk.Label(weight_frame, text="Max:").pack(side=tk.LEFT)
        self.max_weight_var = tk.StringVar(value="20")
        ttk.Spinbox(weight_frame, from_=10, to=50, textvariable=self.max_weight_var, width=5).pack(side=tk.LEFT, padx=5)
        
        # Generate button
        ttk.Button(gen_frame, text="Generate New Graph", command=self.generate_graph).pack(fill=tk.X, pady=5)
        
        # Selection section
        select_frame = ttk.LabelFrame(control_frame, text="Node Selection", padding="5")
        select_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(select_frame, text="Click on nodes in the graph to select:").pack(anchor=tk.W)
        
        # Source node display
        source_frame = ttk.Frame(select_frame)
        source_frame.pack(fill=tk.X, pady=2)
        ttk.Label(source_frame, text="Source:").pack(side=tk.LEFT)
        self.source_label = ttk.Label(source_frame, text="None", foreground="blue", font=("Arial", 10, "bold"))
        self.source_label.pack(side=tk.LEFT, padx=(10, 0))
        
        # Destination node display
        dest_frame = ttk.Frame(select_frame)
        dest_frame.pack(fill=tk.X, pady=2)
        ttk.Label(dest_frame, text="Destination:").pack(side=tk.LEFT)
        self.dest_label = ttk.Label(dest_frame, text="None", foreground="red", font=("Arial", 10, "bold"))
        self.dest_label.pack(side=tk.LEFT, padx=(10, 0))
        
        # Clear selection button
        ttk.Button(select_frame, text="Clear Selection", command=self.clear_selection).pack(fill=tk.X, pady=5)
        
        # Algorithm section
        algo_frame = ttk.LabelFrame(control_frame, text="Algorithm", padding="5")
        algo_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Find path button
        self.find_path_btn = ttk.Button(algo_frame, text="Find Shortest Path", 
                                       command=self.find_shortest_path, state=tk.DISABLED)
        self.find_path_btn.pack(fill=tk.X, pady=5)
        
        # Results section
        results_frame = ttk.LabelFrame(control_frame, text="Results", padding="5")
        results_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Path display
        ttk.Label(results_frame, text="Shortest Path:").pack(anchor=tk.W)
        self.path_text = tk.Text(results_frame, height=3, width=25, wrap=tk.WORD)
        self.path_text.pack(fill=tk.X, pady=(0, 5))
        
        # Distance display
        ttk.Label(results_frame, text="Total Distance:").pack(anchor=tk.W)
        self.distance_label = ttk.Label(results_frame, text="N/A", font=("Arial", 12, "bold"))
        self.distance_label.pack(anchor=tk.W)
        
        # Legend section
        legend_frame = ttk.LabelFrame(control_frame, text="Legend", padding="5")
        legend_frame.pack(fill=tk.X)
        
        legend_items = [
            ("Source Node", self.colors['source_node']),
            ("Destination Node", self.colors['destination_node']),
            ("Shortest Path", self.colors['path_node']),
            ("Visited Nodes", self.colors['visited_node']),
            ("Unvisited Nodes", self.colors['default_node'])
        ]
        
        for text, color in legend_items:
            item_frame = ttk.Frame(legend_frame)
            item_frame.pack(fill=tk.X, pady=1)
            
            # Color indicator
            color_label = tk.Label(item_frame, text="●", fg=color, font=("Arial", 12))
            color_label.pack(side=tk.LEFT)
            
            # Text
            ttk.Label(item_frame, text=text, font=("Arial", 8)).pack(side=tk.LEFT, padx=(5, 0))
    
    def setup_graph_display(self, parent):
        """Set up the matplotlib graph display."""
        graph_frame = ttk.LabelFrame(parent, text="Graph Visualization", padding="5")
        graph_frame.grid(row=0, column=1, rowspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Create matplotlib figure
        self.figure = Figure(figsize=(8, 6), dpi=100)
        self.ax = self.figure.add_subplot(111)
        
        # Create canvas
        self.canvas = FigureCanvasTkAgg(self.figure, graph_frame)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Bind click events
        self.canvas.mpl_connect('button_press_event', self.on_node_click)
        
        # Initial message
        self.ax.text(0.5, 0.5, 'Click "Generate New Graph" to start', 
                    ha='center', va='center', transform=self.ax.transAxes, 
                    fontsize=14, style='italic')
        self.ax.set_xlim(0, 1)
        self.ax.set_ylim(0, 1)
        self.ax.axis('off')
        
    def setup_status_bar(self, parent):
        """Set up the status bar."""
        self.status_var = tk.StringVar(value="Ready - Generate a graph to begin")
        status_bar = ttk.Label(parent, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        
    def generate_graph(self):
        """Generate a new random graph."""
        try:
            # Get parameters
            num_nodes = int(self.nodes_var.get())
            density = self.density_var.get()
            min_weight = int(self.min_weight_var.get())
            max_weight = int(self.max_weight_var.get())
            
            if min_weight >= max_weight:
                messagebox.showerror("Error", "Minimum weight must be less than maximum weight")
                return
            
            # Clear previous selections
            self.clear_selection()
            
            # Generate graph
            self.status_var.set("Generating graph...")
            self.root.update()
            
            self.graph = nx.Graph()
            self.graph.add_nodes_from(range(num_nodes))
            
            # Create spanning tree for connectivity
            nodes = list(range(num_nodes))
            random.shuffle(nodes)
            
            for i in range(1, len(nodes)):
                parent = random.choice(nodes[:i])
                weight = random.randint(min_weight, max_weight)
                self.graph.add_edge(nodes[i], parent, weight=weight)
            
            # Add additional random edges
            for i in range(num_nodes):
                for j in range(i + 1, num_nodes):
                    if not self.graph.has_edge(i, j) and random.random() < density:
                        weight = random.randint(min_weight, max_weight)
                        self.graph.add_edge(i, j, weight=weight)
            
            # Generate layout
            self.pos = nx.spring_layout(self.graph, seed=42, k=2, iterations=50)
            
            # Draw graph
            self.draw_graph()
            
            self.status_var.set(f"Graph generated: {num_nodes} nodes, {self.graph.number_of_edges()} edges")
            
        except ValueError as e:
            messagebox.showerror("Error", f"Invalid input: {e}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate graph: {e}")
    
    def draw_graph(self):
        """Draw the graph with current state."""
        if self.graph is None:
            return
        
        self.ax.clear()
        
        # Determine node colors
        node_colors = []
        for node in self.graph.nodes:
            if self.shortest_path and node in self.shortest_path:
                if node == self.selected_source:
                    node_colors.append(self.colors['source_node'])
                elif node == self.selected_destination:
                    node_colors.append(self.colors['destination_node'])
                else:
                    node_colors.append(self.colors['path_node'])
            elif self.visited_nodes and node in self.visited_nodes:
                node_colors.append(self.colors['visited_node'])
            elif node == self.selected_source:
                node_colors.append(self.colors['source_node'])
            elif node == self.selected_destination:
                node_colors.append(self.colors['destination_node'])
            else:
                node_colors.append(self.colors['default_node'])
        
        # Draw edges
        nx.draw_networkx_edges(self.graph, self.pos, ax=self.ax, 
                              edge_color=self.colors['default_edge'], width=1, alpha=0.6)
        
        # Draw path edges
        if self.shortest_path and len(self.shortest_path) > 1:
            path_edges = [(self.shortest_path[i], self.shortest_path[i+1]) 
                         for i in range(len(self.shortest_path)-1)]
            nx.draw_networkx_edges(self.graph, self.pos, edgelist=path_edges, ax=self.ax,
                                  edge_color=self.colors['path_edge'], width=3)
        
        # Draw nodes
        nx.draw_networkx_nodes(self.graph, self.pos, ax=self.ax, node_color=node_colors,
                              node_size=500, alpha=0.9)
        
        # Draw node labels
        nx.draw_networkx_labels(self.graph, self.pos, ax=self.ax, font_size=10, font_weight='bold')
        
        # Draw edge labels (weights)
        edge_labels = nx.get_edge_attributes(self.graph, 'weight')
        nx.draw_networkx_edge_labels(self.graph, self.pos, edge_labels, ax=self.ax, font_size=8)
        
        # Set title
        title = "Interactive Graph - Click nodes to select source and destination"
        if self.shortest_path and self.path_distance is not None:
            title = f"Shortest Path Found - Distance: {self.path_distance:.1f}"
        
        self.ax.set_title(title, fontsize=12, fontweight='bold')
        self.ax.axis('off')
        
        self.canvas.draw()
    
    def on_node_click(self, event):
        """Handle node click events."""
        if self.graph is None or event.inaxes != self.ax:
            return
        
        # Find closest node to click
        click_pos = (event.xdata, event.ydata)
        if click_pos[0] is None or click_pos[1] is None:
            return
        
        min_distance = float('inf')
        closest_node = None
        
        for node, pos in self.pos.items():
            distance = ((pos[0] - click_pos[0])**2 + (pos[1] - click_pos[1])**2)**0.5
            if distance < min_distance:
                min_distance = distance
                closest_node = node
        
        # Only select if click is close enough to a node
        if min_distance < 0.1:  # Adjust threshold as needed
            self.select_node(closest_node)
    
    def select_node(self, node):
        """Select a node as source or destination."""
        if self.selected_source is None:
            # Select as source
            self.selected_source = node
            self.source_label.config(text=f"Node {node}")
            self.status_var.set(f"Source selected: Node {node}. Click another node for destination.")
        elif self.selected_destination is None and node != self.selected_source:
            # Select as destination
            self.selected_destination = node
            self.dest_label.config(text=f"Node {node}")
            self.find_path_btn.config(state=tk.NORMAL)
            self.status_var.set(f"Destination selected: Node {node}. Click 'Find Shortest Path'.")
        elif node == self.selected_source:
            # Deselect source
            self.selected_source = None
            self.source_label.config(text="None")
            if self.selected_destination is not None:
                # Move destination to source
                self.selected_source = self.selected_destination
                self.selected_destination = None
                self.source_label.config(text=f"Node {self.selected_source}")
                self.dest_label.config(text="None")
                self.find_path_btn.config(state=tk.DISABLED)
            self.status_var.set("Source deselected. Click a node to select source.")
        elif node == self.selected_destination:
            # Deselect destination
            self.selected_destination = None
            self.dest_label.config(text="None")
            self.find_path_btn.config(state=tk.DISABLED)
            self.status_var.set("Destination deselected. Click a node to select destination.")
        else:
            # Replace destination
            self.selected_destination = node
            self.dest_label.config(text=f"Node {node}")
            self.find_path_btn.config(state=tk.NORMAL)
            self.status_var.set(f"Destination changed to: Node {node}. Click 'Find Shortest Path'.")
        
        # Clear previous path
        self.shortest_path = None
        self.path_distance = None
        self.visited_nodes = None
        self.path_text.delete(1.0, tk.END)
        self.distance_label.config(text="N/A")
        
        self.draw_graph()
    
    def clear_selection(self):
        """Clear all selections and results."""
        self.selected_source = None
        self.selected_destination = None
        self.shortest_path = None
        self.path_distance = None
        self.visited_nodes = None
        
        self.source_label.config(text="None")
        self.dest_label.config(text="None")
        self.find_path_btn.config(state=tk.DISABLED)
        self.path_text.delete(1.0, tk.END)
        self.distance_label.config(text="N/A")
        
        if self.graph is not None:
            self.draw_graph()
        
        self.status_var.set("Selection cleared. Click nodes to select source and destination.")
    
    def find_shortest_path(self):
        """Find and display the shortest path using Dijkstra's algorithm."""
        if self.selected_source is None or self.selected_destination is None:
            messagebox.showwarning("Warning", "Please select both source and destination nodes.")
            return
        
        try:
            self.status_var.set("Finding shortest path...")
            self.root.update()
            
            # Run Dijkstra's algorithm
            path, distance, visited = self.dijkstra_algorithm(self.selected_source, self.selected_destination)
            
            if distance == float('infinity'):
                messagebox.showinfo("No Path", "No path found between the selected nodes!")
                self.status_var.set("No path found between selected nodes.")
                return
            
            # Store results
            self.shortest_path = path
            self.path_distance = distance
            self.visited_nodes = visited
            
            # Update display
            self.update_results_display()
            self.draw_graph()
            
            self.status_var.set(f"Shortest path found! Distance: {distance:.1f}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to find shortest path: {e}")
            self.status_var.set("Error occurred while finding path.")
    
    def dijkstra_algorithm(self, source: int, destination: int) -> Tuple[List[int], float, Set[int]]:
        """
        Implement Dijkstra's shortest path algorithm.
        
        Args:
            source: Source node ID
            destination: Destination node ID
            
        Returns:
            Tuple containing:
            - List of nodes in shortest path
            - Total distance of shortest path
            - Set of visited nodes during algorithm execution
        """
        if source == destination:
            return [source], 0.0, {source}
        
        # Initialize distances and predecessors
        distances = {node: float('infinity') for node in self.graph.nodes}
        predecessors = {node: None for node in self.graph.nodes}
        visited = set()
        
        distances[source] = 0
        
        # Priority queue: (distance, node)
        pq = [(0, source)]
        
        while pq:
            current_distance, current_node = heapq.heappop(pq)
            
            # Skip if already visited
            if current_node in visited:
                continue
                
            # Mark as visited
            visited.add(current_node)
            
            # If we reached destination, we can stop
            if current_node == destination:
                break
            
            # Check all neighbors
            for neighbor in self.graph.neighbors(current_node):
                if neighbor not in visited:
                    edge_weight = self.graph[current_node][neighbor]['weight']
                    tentative_distance = current_distance + edge_weight
                    
                    # If we found a shorter path, update it
                    if tentative_distance < distances[neighbor]:
                        distances[neighbor] = tentative_distance
                        predecessors[neighbor] = current_node
                        heapq.heappush(pq, (tentative_distance, neighbor))
        
        # Reconstruct path
        path = []
        current = destination
        
        # Check if destination is reachable
        if distances[destination] == float('infinity'):
            return [], float('infinity'), visited
        
        while current is not None:
            path.append(current)
            current = predecessors[current]
        
        path.reverse()
        
        return path, distances[destination], visited
    
    def update_results_display(self):
        """Update the results display with current path information."""
        if self.shortest_path:
            # Update path text
            path_str = " → ".join(f"Node {node}" for node in self.shortest_path)
            self.path_text.delete(1.0, tk.END)
            self.path_text.insert(1.0, path_str)
            
            # Update distance
            self.distance_label.config(text=f"{self.path_distance:.1f}")
        else:
            self.path_text.delete(1.0, tk.END)
            self.distance_label.config(text="N/A")


def main():
    """Main function to run the GUI application."""
    # Create main window
    root = tk.Tk()
    
    # Set window icon (optional)
    try:
        # You can add an icon file here if you have one
        # root.iconbitmap('icon.ico')
        pass
    except:
        pass
    
    # Create application
    app = DijkstraGUIApp(root)
    
    # Center window on screen
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    # Start the GUI event loop
    root.mainloop()


if __name__ == "__main__":
    main()