"""
Campus Graph: Graph data structure and pathfinding algorithms
Implements a modern campus navigation graph with BFS and DFS algorithms.
Uses adjacency list representation for efficient campus location pathfinding.
"""

from collections import deque, defaultdict
from typing import List, Dict, Set, Tuple, Optional


class CampusGraph:
    """
    A modern graph implementation for campus navigation.
    Represents campus locations as nodes and pathways as weighted edges.
    Supports BFS for shortest paths and DFS for reachability analysis.
    """
    
    def __init__(self):
        """Initialize an empty campus graph."""
        self.adjacency_list = defaultdict(list)
        self.locations = set()
    
    def add_location(self, location: str) -> None:
        """
        Add a new campus location to the graph.
        
        Args:
            location: Name of the campus location
            
        Example:
            graph.add_location("Library")
        """
        if location not in self.locations:
            self.locations.add(location)
            if location not in self.adjacency_list:
                self.adjacency_list[location] = []
    
    def connect_locations(self, location1: str, location2: str, distance: float = 100.0) -> None:
        """
        Create a bidirectional path between two campus locations.
        
        Args:
            location1: First campus location
            location2: Second campus location
            distance: Distance between locations in meters (default: 100m)
            
        Example:
            graph.connect_locations("Library", "Cafeteria", 250)
        """
        # Ensure both locations exist
        self.add_location(location1)
        self.add_location(location2)
        
        # Avoid duplicate edges
        neighbors_1 = [neighbor for neighbor, _ in self.adjacency_list[location1]]
        neighbors_2 = [neighbor for neighbor, _ in self.adjacency_list[location2]]
        
        if location2 not in neighbors_1:
            self.adjacency_list[location1].append((location2, distance))
        if location1 not in neighbors_2:
            self.adjacency_list[location2].append((location1, distance))
    
    def get_neighbors(self, location: str) -> List[Tuple[str, float]]:
        """
        Get all neighboring locations from a given location.
        
        Args:
            location: Campus location
            
        Returns:
            List of tuples (neighbor_location, distance)
            
        Example:
            neighbors = graph.get_neighbors("Library")
        """
        return self.adjacency_list.get(location, [])
    
    def find_shortest_path(self, start: str, end: str) -> Tuple[Optional[List[str]], float]:
        """
        Find the shortest path between two campus locations using BFS.
        
        Args:
            start: Starting location
            end: Destination location
            
        Returns:
            Tuple of (path_list, total_distance)
            Returns (None, 0) if no path exists
            
        Example:
            path, distance = graph.find_shortest_path("Library", "Cafeteria")
            if path:
                print(f"Path: {' → '.join(path)}")
                print(f"Distance: {distance}m")
        """
        if start not in self.locations or end not in self.locations:
            return None, 0
        
        if start == end:
            return [start], 0
        
        # BFS to find shortest path
        visited = set()
        queue = deque([(start, [start], 0)])  # (current, path, distance)
        visited.add(start)
        
        while queue:
            current, path, total_distance = queue.popleft()
            
            if current == end:
                return path, total_distance
            
            for neighbor, distance in self.get_neighbors(current):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, path + [neighbor], total_distance + distance))
        
        return None, 0
    
    def get_reachable_locations(self, start: str) -> Set[str]:
        """
        Find all locations reachable from a starting location using DFS.
        
        Args:
            start: Starting location for exploration
            
        Returns:
            Set of all reachable locations (including the start location)
            
        Example:
            reachable = graph.get_reachable_locations("Library")
            print(f"Can reach: {reachable}")
        """
        if start not in self.locations:
            return set()
        
        visited = set()
        
        def dfs(location):
            """Recursive DFS helper function."""
            if location in visited:
                return
            visited.add(location)
            
            for neighbor, _ in self.get_neighbors(location):
                if neighbor not in visited:
                    dfs(neighbor)
        
        dfs(start)
        return visited
    
    def get_locations(self) -> List[str]:
        """
        Get all campus locations in the graph.
        
        Returns:
            Sorted list of all locations
            
        Example:
            all_locations = graph.get_locations()
        """
        return sorted(list(self.locations))
    
    def get_edges(self) -> List[Tuple[str, str, float]]:
        """
        Get all paths (edges) in the graph without duplicates.
        
        Returns:
            List of tuples (location1, location2, distance)
            
        Example:
            edges = graph.get_edges()
        """
        edges = []
        seen = set()
        
        for location in self.adjacency_list:
            for neighbor, distance in self.adjacency_list[location]:
                edge = tuple(sorted([location, neighbor]))
                if edge not in seen:
                    edges.append((location, neighbor, distance))
                    seen.add(edge)
        
        return edges
    
    def is_connected(self) -> bool:
        """
        Check if the graph is fully connected (one can reach all locations from any location).
        
        Returns:
            True if graph is connected, False otherwise
            
        Example:
            if graph.is_connected():
                print("Campus is fully connected!")
        """
        if not self.locations:
            return True
        
        start = next(iter(self.locations))
        reachable = self.get_reachable_locations(start)
        return len(reachable) == len(self.locations)
    
    def get_graph_stats(self) -> Dict:
        """
        Get comprehensive statistics about the campus graph.
        
        Returns:
            Dictionary with graph statistics
            
        Example:
            stats = graph.get_graph_stats()
            print(f"Locations: {stats['total_locations']}")
        """
        edges = self.get_edges()
        total_distance = sum(distance for _, _, distance in edges)
        
        return {
            "total_locations": len(self.locations),
            "total_paths": len(edges),
            "is_connected": self.is_connected(),
            "total_distance": total_distance,
            "average_distance": total_distance / len(edges) if edges else 0
        }

