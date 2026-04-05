# Campus Pathfinder

A comprehensive graph-based pathfinding application for navigating campus locations using advanced traversal algorithms. Built with Python and custom tkinter UI.

## Features

### Core Functionality

- **Add Campus Locations**: Create nodes representing different campus buildings and areas
- **Connect Locations**: Establish paths between locations with customizable distances
- **Find Shortest Path**: Use BFS (Breadth-First Search) to find the optimal route between two locations
- **Display Reachable Locations**: View all accessible locations from a starting point
- **Traversal Visualization**: See the order in which locations are visited during traversal

### Data Structures Implemented

1. **Graph (Adjacency List)**: Efficient representation of campus locations and connections
2. **Queue**: Used in BFS algorithm for level-by-level exploration
3. **Dictionary**: Python's `defaultdict` for storing graph adjacency lists and efficient lookups

### Algorithms Implemented

#### Breadth-First Search (BFS)

- **Purpose**: Finding the shortest path between two locations
- **Time Complexity**: O(V + E) where V is vertices and E is edges
- **Use Case**: Finding minimum number of stops to reach a destination
- **Features**:
  - `bfs_shortest_path()`: Returns path and traversal order
  - `bfs_shortest_path_with_distance()`: Returns path with total distance
  - `bfs_all_reachable()`: Finds all reachable locations

#### Depth-First Search (DFS)

- **Purpose**: Exploring all connected locations deeply
- **Time Complexity**: O(V + E)
- **Use Case**: Finding all locations connected to a starting point
- **Features**:
  - `dfs_traversal()`: Returns visited nodes and traversal order
  - Uses recursive approach with visited set

## Project Structure

```
campus-pathfinder/
├── graph.py                 # Core graph implementation and algorithms
├── campus_pathfinder.py     # tkinter UI application
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Installation

### Prerequisites

- Python 3.8+
- pip (Python package manager)

### Setup Instructions

1. **Clone or navigate to the project directory**

   ```bash
   cd campus-pathfinder
   ```

2. **Create a virtual environment (recommended)**

   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment**
   - **Windows**:
     ```bash
     venv\Scripts\activate
     ```
   - **macOS/Linux**:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Running the Application

```bash
python campus_pathfinder.py
```

The application will launch with a dark-themed GUI featuring:

- Left panel: Input controls for graph operations
- Right panel: Output display with graph status and results

### User Interface Guide

#### Adding Locations

1. Enter the location name in the "Location name" field
2. Click "Add Location"
3. Location appears in the Locations list

#### Adding Connections

1. Enter starting location in "From location"
2. Enter destination location in "To location"
3. Optionally enter distance (default: 1.0)
4. Click "Add Connection"
5. Connection appears in the Connections list

#### Finding Shortest Path

1. Enter starting location in "Start location"
2. Enter destination location in "End location"
3. Click "Find Path (BFS)"
4. Results display:
   - Shortest path as a sequence of locations
   - Number of steps
   - Total distance
   - Traversal order

#### Performing Traversals

1. Enter starting location in "Start location" (Traversal section)
2. Choose traversal method:
   - **DFS Traversal**: Depth-first exploration
   - **BFS Reachable**: Breadth-first exploration of reachable locations
3. Results display:
   - Traversal order (visiting sequence)
   - All reachable locations
   - Count of reachable locations

#### Clearing Data

- Click "Clear All" to reset the entire graph

### Example Usage

#### Scenario: Building a Campus Map

1. **Add these locations**:
   - Library
   - Science Building
   - Engineering Wing
   - Student Center
   - Cafeteria
   - Dormitory

2. **Add these connections**:
   - Library ↔ Science Building (distance: 1.5)
   - Science Building ↔ Engineering Wing (distance: 2.0)
   - Student Center ↔ Cafeteria (distance: 0.5)
   - Library ↔ Student Center (distance: 1.0)
   - Cafeteria ↔ Dormitory (distance: 1.2)

3. **Find paths**:
   - From Library to Engineering Wing
   - From Student Center to Science Building

4. **Explore traversal**:
   - DFS from Library
   - BFS reachable from Science Building

## Algorithm Details

### BFS Algorithm Flow

```
1. Initialize: visited set, queue with start node, traversal list
2. While queue is not empty:
   - Dequeue node and path
   - Add to traversal list
   - If node is destination, return path
   - For each unvisited neighbor:
     - Mark as visited
     - Add to queue with updated path
3. Return "No path found" if queue empties
```

### DFS Algorithm Flow

```
1. Initialize: visited set, traversal list
2. Call recursive DFS helper on start node
3. DFS Helper:
   - Mark node as visited
   - Add to traversal list
   - For each unvisited neighbor:
     - Recursively call DFS helper
4. Return visited nodes sorted
```

## Graph Data Structure

### Adjacency List Representation

```python
graph = {
    'Library': [('Science Building', 1.5), ('Student Center', 1.0)],
    'Science Building': [('Library', 1.5), ('Engineering Wing', 2.0)],
    'Engineering Wing': [('Science Building', 2.0)],
    ...
}
```

### Advantages

- Memory efficient for sparse graphs
- Fast neighbor lookups
- Ideal for BFS and DFS traversals

## Time and Space Complexity Analysis

| Operation          | Time Complexity | Space Complexity |
| ------------------ | --------------- | ---------------- |
| Add Node           | O(1)            | O(1)             |
| Add Edge           | O(1)            | O(1)             |
| BFS Shortest Path  | O(V + E)        | O(V)             |
| DFS Traversal      | O(V + E)        | O(V)             |
| Get Neighbors      | O(degree)       | O(degree)        |
| Check Connectivity | O(V + E)        | O(V)             |

Where V = number of vertices (nodes) and E = number of edges

## Code Examples

### Using the Graph Module Programmatically

```python
from graph import Graph

# Create a graph
campus = Graph()

# Add locations
campus.add_node("Library")
campus.add_node("Science Building")

# Add connections
campus.add_edge("Library", "Science Building", 1.5)

# Find shortest path
path, distance, traversal = campus.bfs_shortest_path_with_distance("Library", "Science Building")
print(f"Path: {' → '.join(path)}")
print(f"Distance: {distance}")

# Get all reachable locations
reachable, order = campus.bfs_all_reachable("Library")
print(f"Reachable: {reachable}")

# DFS traversal
visited, traversal = campus.dfs_traversal("Library")
print(f"DFS Order: {' → '.join(traversal)}")
```

## Features Implemented

✓ Graph data structure using adjacency list  
✓ BFS shortest path algorithm  
✓ BFS all reachable nodes  
✓ DFS traversal algorithm  
✓ Add/remove nodes dynamically  
✓ Add/remove edges with distances  
✓ Graph connectivity check  
✓ Custom tkinter UI with dark theme  
✓ Real-time graph visualization  
✓ Detailed traversal order display  
✓ Distance-aware pathfinding

## Troubleshooting

### "customtkinter not found" Error

```bash
pip install customtkinter
```

### Graph not updating

- Ensure both locations exist before adding a connection
- Use exact location names (case-sensitive)

### No path found between connected nodes

- Verify the graph is connected by checking the status display
- Check if location names have typos

## Performance Considerations

- **Small graphs** (< 100 nodes): All operations are virtually instant
- **Medium graphs** (100-1000 nodes): BFS/DFS takes < 100ms
- **Large graphs** (> 1000 nodes): Consider optimizations like:
  - Bidirectional BFS for very long paths
  - Dijkstra's algorithm for weighted shortest paths
  - A\* algorithm with heuristics

## Future Enhancements

- [ ] Real-time visualization with node/edge drawing
- [ ] Dijkstra's algorithm for weighted shortest paths
- [ ] A\* pathfinding with admissible heuristics
- [ ] Save/load graph configurations
- [ ] Import campus maps from CSV/JSON
- [ ] Multiple pathfinding modes comparison
- [ ] Route optimization for multiple destinations
- [ ] Time-based routing with opening hours
- [ ] Indoor/outdoor routing distinction
- [ ] Accessibility routing options

## Contributing

To extend this project:

1. Add new algorithms to `graph.py`
2. Create new UI components in `campus_pathfinder.py`
3. Test thoroughly with various graph configurations
4. Update documentation

## License

This project is open source and available for educational use.

## Author

Created as an educational demonstration of graph algorithms and data structures.

---

**For questions or issues**, review the code comments and docstrings for detailed explanations of each function and algorithm.
