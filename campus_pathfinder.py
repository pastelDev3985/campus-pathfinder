"""
Campus Pathfinder: Modern Desktop Application for Campus Navigation
A sophisticated application for finding paths between campus locations using BFS and DFS algorithms.
Built with CustomTkinter for a modern, sleek user interface.
"""

import customtkinter as ctk
from tkinter import messagebox
from graph import CampusGraph
from typing import Optional
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import networkx as nx


class ModernLabel(ctk.CTkLabel):
    """Custom label with modern styling."""
    pass


class ModernButton(ctk.CTkButton):
    """Custom button with modern styling and hover effects."""
    pass


class CampusPathFinderApp:
    """Modern Campus Path Finder Application with CustomTkinter UI."""
    
    # Color scheme - Modern soft palette
    COLORS = {
        "bg_primary": "#1a1a2e",      # Dark navy
        "bg_secondary": "#16213e",    # Darker navy
        "bg_tertiary": "#0f3460",     # Deep blue
        "accent_blue": "#e94560",     # Coral/pink accent
        "accent_green": "#06d6a0",    # Mint green
        "accent_yellow": "#ffd60a",   # Golden yellow
        "accent_orange": "#ff6b35",   # Orange
        "accent_purple": "#8b5cf6",   # Purple
        "text_primary": "#ffffff",    # White
        "text_secondary": "#b0b0b0",  # Light gray
        "card_bg": "#16213e",
        "success": "#06d6a0",
        "error": "#e94560",
    }
    
    def __init__(self, root):
        """Initialize the Campus Path Finder application."""
        self.root = root
        self.root.title("Campus Path Finder")
        self.root.geometry("1400x850")
        self.root.minsize(1000, 700)
        
        # Set modern dark theme
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        self.root.configure(fg_color=self.COLORS["bg_primary"])
        
        # Initialize graph with sample data
        self.graph = CampusGraph()
        self.current_section = "add_location"
        
        # Load sample campus data
        self.load_sample_data()
        
        # Create UI
        self.setup_ui()
    
    def load_sample_data(self):
        """Load sample campus locations and paths for demonstration."""
        # Sample locations
        sample_locations = [
            "Library", "Cafeteria", "Engineering Block", "Science Lab",
            "Admin Building", "Arts Building", "Sports Complex", "Auditorium",
            "Medical Center", "Student Center"
        ]
        
        for location in sample_locations:
            self.graph.add_location(location)
        
        # Sample connections (paths between locations)
        sample_paths = [
            ("Library", "Cafeteria", 250),
            ("Library", "Admin Building", 300),
            ("Cafeteria", "Engineering Block", 400),
            ("Cafeteria", "Sports Complex", 350),
            ("Engineering Block", "Science Lab", 150),
            ("Science Lab", "Medical Center", 200),
            ("Admin Building", "Arts Building", 280),
            ("Arts Building", "Auditorium", 220),
            ("Auditorium", "Student Center", 180),
            ("Student Center", "Sports Complex", 300),
            ("Engineering Block", "Admin Building", 500),
            ("Library", "Science Lab", 450),
        ]
        
        for loc1, loc2, distance in sample_paths:
            self.graph.connect_locations(loc1, loc2, distance)
    
    def setup_ui(self):
        """Set up the user interface with header, sidebar, and main content areas."""
        # Main container
        main_container = ctk.CTkFrame(self.root, fg_color=self.COLORS["bg_primary"])
        main_container.pack(fill="both", expand=True)
        
        # ============ HEADER ============
        self.create_header(main_container)
        
        # Content area with sidebar and main content
        content_frame = ctk.CTkFrame(main_container, fg_color=self.COLORS["bg_primary"])
        content_frame.pack(fill="both", expand=True)
        
        # ============ SIDEBAR ============
        self.create_sidebar(content_frame)
        
        # ============ MAIN CONTENT AREA ============
        self.main_content_frame = ctk.CTkFrame(content_frame, fg_color=self.COLORS["bg_primary"])
        self.main_content_frame.pack(side="right", fill="both", expand=True, padx=15, pady=15)
        
        # Show initial section
        self.show_section("add_location")
    
    def create_header(self, parent):
        """Create the top header bar with title and subtitle."""
        header_frame = ctk.CTkFrame(parent, fg_color=self.COLORS["bg_secondary"], height=100)
        header_frame.pack(fill="x", padx=0, pady=0)
        header_frame.pack_propagate(False)
        
        header_content = ctk.CTkFrame(header_frame, fg_color=self.COLORS["bg_secondary"])
        header_content.pack(fill="both", expand=True, padx=20, pady=15)
        
        # Title
        title = ctk.CTkLabel(
            header_content,
            text="🏫 Campus Path Finder",
            font=("Segoe UI", 28, "bold"),
            text_color=self.COLORS["text_primary"]
        )
        title.pack(anchor="w")
        
        # Subtitle
        subtitle = ctk.CTkLabel(
            header_content,
            text="Find the shortest routes between campus locations • Explore all reachable areas",
            font=("Segoe UI", 12),
            text_color=self.COLORS["text_secondary"]
        )
        subtitle.pack(anchor="w", pady=(5, 0))
    
    def create_sidebar(self, parent):
        """Create the sidebar navigation with section buttons."""
        sidebar_frame = ctk.CTkFrame(
            parent,
            fg_color=self.COLORS["bg_secondary"],
            width=220,
            corner_radius=0
        )
        sidebar_frame.pack(side="left", fill="y", padx=0, pady=0)
        sidebar_frame.pack_propagate(False)
        
        # Sidebar title
        sidebar_title = ctk.CTkLabel(
            sidebar_frame,
            text="NAVIGATION",
            font=("Segoe UI", 10, "bold"),
            text_color=self.COLORS["accent_blue"]
        )
        sidebar_title.pack(pady=20, padx=15, anchor="w")
        
        # Navigation buttons
        nav_items = [
            ("add_location", "➕ Add Location", self.COLORS["accent_blue"]),
            ("connect_paths", "🔗 Connect Paths", self.COLORS["accent_green"]),
            ("find_path", "🚩 Find Shortest Path", self.COLORS["accent_yellow"]),
            ("view_reachable", "🌐 Reachable Locations", self.COLORS["accent_orange"]),
            ("view_graph", "📊 View Graph", self.COLORS["accent_purple"]),
            ("interactive_graph", "🌐 Network Graph", self.COLORS["accent_blue"]),
        ]
        
        self.nav_buttons = {}
        for section_id, label, color in nav_items:
            btn = ctk.CTkButton(
                sidebar_frame,
                text=label,
                font=("Segoe UI", 12, "bold"),
                fg_color=self.COLORS["bg_secondary"],
                text_color=self.COLORS["text_secondary"],
                hover_color=self.COLORS["bg_tertiary"],
                border_width=2,
                border_color=self.COLORS["bg_secondary"],
                corner_radius=10,
                height=45,
                command=lambda sid=section_id: self.show_section(sid)
            )
            btn.pack(padx=10, pady=8, fill="x")
            self.nav_buttons[section_id] = (btn, color)
        
        # Separator
        separator = ctk.CTkFrame(sidebar_frame, fg_color=self.COLORS["bg_tertiary"], height=1)
        separator.pack(fill="x", pady=20, padx=10)
        
        # Clear graph button
        clear_btn = ctk.CTkButton(
            sidebar_frame,
            text="🗑️ Clear All Data",
            font=("Segoe UI", 11, "bold"),
            fg_color=self.COLORS["error"],
            hover_color="#d32f2f",
            corner_radius=10,
            height=40,
            command=self.clear_graph
        )
        clear_btn.pack(padx=10, pady=10, fill="x")
        
        # Status display at bottom
        status_label = ctk.CTkLabel(
            sidebar_frame,
            text=f"📍 Locations: {len(self.graph.get_locations())}\n🔄 Connections: {len(self.graph.get_edges())}",
            font=("Segoe UI", 10),
            text_color=self.COLORS["text_secondary"],
            justify="left"
        )
        status_label.pack(padx=15, pady=20, anchor="w")
        self.status_label = status_label
    
    def show_section(self, section_id):
        """Switch to a different section and update the UI."""
        # Clear previous content
        for widget in self.main_content_frame.winfo_children():
            widget.destroy()
        
        # Update button styling
        for btn_id, (btn, color) in self.nav_buttons.items():
            if btn_id == section_id:
                btn.configure(
                    fg_color=color,
                    text_color=self.COLORS["bg_primary"],
                    border_color=color
                )
            else:
                btn.configure(
                    fg_color=self.COLORS["bg_secondary"],
                    text_color=self.COLORS["text_secondary"],
                    border_color=self.COLORS["bg_secondary"]
                )
        
        self.current_section = section_id
        
        # Load the appropriate section
        if section_id == "add_location":
            self.create_add_location_section()
        elif section_id == "connect_paths":
            self.create_connect_paths_section()
        elif section_id == "find_path":
            self.create_find_path_section()
        elif section_id == "view_reachable":
            self.create_view_reachable_section()
        elif section_id == "view_graph":
            self.create_view_graph_section()
        elif section_id == "interactive_graph":
            self.create_interactive_graph_section()
    
    def create_card(self, parent, title, description=""):
        """Create a modern card with title and description."""
        card = ctk.CTkFrame(parent, fg_color=self.COLORS["card_bg"], corner_radius=15)
        card.pack(fill="x", pady=10)
        
        # Title
        title_label = ctk.CTkLabel(
            card,
            text=title,
            font=("Segoe UI", 16, "bold"),
            text_color=self.COLORS["text_primary"]
        )
        title_label.pack(anchor="w", padx=20, pady=(20, 5))
        
        # Description
        if description:
            desc_label = ctk.CTkLabel(
                card,
                text=description,
                font=("Segoe UI", 11),
                text_color=self.COLORS["text_secondary"]
            )
            desc_label.pack(anchor="w", padx=20, pady=(0, 15))
        
        # Content frame
        content_frame = ctk.CTkFrame(card, fg_color=self.COLORS["card_bg"])
        content_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        return content_frame
    
    def create_add_location_section(self):
        """Create the Add Location section."""
        # Scroll frame for content
        scroll_frame = ctk.CTkScrollableFrame(
            self.main_content_frame,
            fg_color=self.COLORS["bg_primary"],
            corner_radius=15
        )
        scroll_frame.pack(fill="both", expand=True)
        
        # Main card
        card_content = self.create_card(
            scroll_frame,
            "Add Campus Location",
            "Enter a new campus location to add to the graph"
        )
        
        # Input field
        location_label = ctk.CTkLabel(
            card_content,
            text="Location Name:",
            font=("Segoe UI", 12, "bold"),
            text_color=self.COLORS["text_primary"]
        )
        location_label.pack(anchor="w", pady=(0, 8))
        
        self.add_loc_entry = ctk.CTkEntry(
            card_content,
            placeholder_text="e.g., Dormitory, Student Center...",
            font=("Segoe UI", 12),
            fg_color=self.COLORS["bg_tertiary"],
            border_color=self.COLORS["accent_blue"],
            border_width=2,
            corner_radius=10,
            height=45
        )
        self.add_loc_entry.pack(fill="x", pady=(0, 20))
        
        # Button
        add_btn = ctk.CTkButton(
            card_content,
            text="✓ Add Location",
            font=("Segoe UI", 13, "bold"),
            fg_color=self.COLORS["accent_blue"],
            hover_color="#d63b47",
            corner_radius=10,
            height=45,
            command=self.handle_add_location
        )
        add_btn.pack(fill="x", pady=(0, 15))
        
        # Current locations display
        locations = self.graph.get_locations()
        if locations:
            info_card = self.create_card(
                scroll_frame,
                "Current Locations",
                f"Total: {len(locations)}"
            )
            
            locations_text = ", ".join(sorted(locations))
            locations_label = ctk.CTkLabel(
                info_card,
                text=locations_text,
                font=("Segoe UI", 11),
                text_color=self.COLORS["accent_green"],
                wraplength=600,
                justify="left"
            )
            locations_label.pack(fill="x", pady=10)
    
    def create_connect_paths_section(self):
        """Create the Connect Paths section."""
        scroll_frame = ctk.CTkScrollableFrame(
            self.main_content_frame,
            fg_color=self.COLORS["bg_primary"],
            corner_radius=15
        )
        scroll_frame.pack(fill="both", expand=True)
        
        # Main card
        card_content = self.create_card(
            scroll_frame,
            "Connect Campus Locations",
            "Create a path between two locations"
        )
        
        locations = self.graph.get_locations()
        
        # From location
        from_label = ctk.CTkLabel(
            card_content,
            text="From Location:",
            font=("Segoe UI", 12, "bold"),
            text_color=self.COLORS["text_primary"]
        )
        from_label.pack(anchor="w", pady=(0, 8))
        
        self.from_combo = ctk.CTkComboBox(
            card_content,
            values=locations,
            font=("Segoe UI", 12),
            fg_color=self.COLORS["bg_tertiary"],
            border_color=self.COLORS["accent_green"],
            border_width=2,
            corner_radius=10,
            height=45,
            state="readonly" if locations else "normal"
        )
        self.from_combo.pack(fill="x", pady=(0, 15))
        
        # To location
        to_label = ctk.CTkLabel(
            card_content,
            text="To Location:",
            font=("Segoe UI", 12, "bold"),
            text_color=self.COLORS["text_primary"]
        )
        to_label.pack(anchor="w", pady=(0, 8))
        
        self.to_combo = ctk.CTkComboBox(
            card_content,
            values=locations,
            font=("Segoe UI", 12),
            fg_color=self.COLORS["bg_tertiary"],
            border_color=self.COLORS["accent_green"],
            border_width=2,
            corner_radius=10,
            height=45,
            state="readonly" if locations else "normal"
        )
        self.to_combo.pack(fill="x", pady=(0, 15))
        
        # Distance
        distance_label = ctk.CTkLabel(
            card_content,
            text="Distance (meters):",
            font=("Segoe UI", 12, "bold"),
            text_color=self.COLORS["text_primary"]
        )
        distance_label.pack(anchor="w", pady=(0, 8))
        
        self.distance_entry = ctk.CTkEntry(
            card_content,
            placeholder_text="e.g., 250...",
            font=("Segoe UI", 12),
            fg_color=self.COLORS["bg_tertiary"],
            border_color=self.COLORS["accent_green"],
            border_width=2,
            corner_radius=10,
            height=45
        )
        self.distance_entry.pack(fill="x", pady=(0, 20))
        
        # Button
        connect_btn = ctk.CTkButton(
            card_content,
            text="🔗 Connect Locations",
            font=("Segoe UI", 13, "bold"),
            fg_color=self.COLORS["accent_green"],
            hover_color="#05a882",
            corner_radius=10,
            height=45,
            command=self.handle_connect_paths
        )
        connect_btn.pack(fill="x")
    
    def create_find_path_section(self):
        """Create the Find Shortest Path section."""
        scroll_frame = ctk.CTkScrollableFrame(
            self.main_content_frame,
            fg_color=self.COLORS["bg_primary"],
            corner_radius=15
        )
        scroll_frame.pack(fill="both", expand=True)
        
        # Main card
        card_content = self.create_card(
            scroll_frame,
            "Find Shortest Path (BFS)",
            "Discover the shortest route between two locations"
        )
        
        locations = self.graph.get_locations()
        
        # Start location
        start_label = ctk.CTkLabel(
            card_content,
            text="Start Location:",
            font=("Segoe UI", 12, "bold"),
            text_color=self.COLORS["text_primary"]
        )
        start_label.pack(anchor="w", pady=(0, 8))
        
        self.path_start_combo = ctk.CTkComboBox(
            card_content,
            values=locations,
            font=("Segoe UI", 12),
            fg_color=self.COLORS["bg_tertiary"],
            border_color=self.COLORS["accent_yellow"],
            border_width=2,
            corner_radius=10,
            height=45,
            state="readonly" if locations else "normal"
        )
        self.path_start_combo.pack(fill="x", pady=(0, 15))
        
        # End location
        end_label = ctk.CTkLabel(
            card_content,
            text="Destination Location:",
            font=("Segoe UI", 12, "bold"),
            text_color=self.COLORS["text_primary"]
        )
        end_label.pack(anchor="w", pady=(0, 8))
        
        self.path_end_combo = ctk.CTkComboBox(
            card_content,
            values=locations,
            font=("Segoe UI", 12),
            fg_color=self.COLORS["bg_tertiary"],
            border_color=self.COLORS["accent_yellow"],
            border_width=2,
            corner_radius=10,
            height=45,
            state="readonly" if locations else "normal"
        )
        self.path_end_combo.pack(fill="x", pady=(0, 20))
        
        # Button
        find_btn = ctk.CTkButton(
            card_content,
            text="🚀 Find Shortest Path",
            font=("Segoe UI", 13, "bold"),
            fg_color=self.COLORS["accent_yellow"],
            hover_color="#e6c200",
            text_color="#000",
            corner_radius=10,
            height=45,
            command=self.handle_find_path
        )
        find_btn.pack(fill="x")
        
        # Results display
        self.path_result_frame = ctk.CTkFrame(scroll_frame, fg_color=self.COLORS["bg_primary"])
        self.path_result_frame.pack(fill="both", expand=True, pady=(20, 0))
    
    def create_view_reachable_section(self):
        """Create the View Reachable Locations section."""
        scroll_frame = ctk.CTkScrollableFrame(
            self.main_content_frame,
            fg_color=self.COLORS["bg_primary"],
            corner_radius=15
        )
        scroll_frame.pack(fill="both", expand=True)
        
        # Main card
        card_content = self.create_card(
            scroll_frame,
            "Explore Reachable Locations",
            "Find all locations you can reach from a starting point using DFS"
        )
        
        locations = self.graph.get_locations()
        
        # Start location
        start_label = ctk.CTkLabel(
            card_content,
            text="Starting Location:",
            font=("Segoe UI", 12, "bold"),
            text_color=self.COLORS["text_primary"]
        )
        start_label.pack(anchor="w", pady=(0, 8))
        
        self.reach_start_combo = ctk.CTkComboBox(
            card_content,
            values=locations,
            font=("Segoe UI", 12),
            fg_color=self.COLORS["bg_tertiary"],
            border_color=self.COLORS["accent_orange"],
            border_width=2,
            corner_radius=10,
            height=45,
            state="readonly" if locations else "normal"
        )
        self.reach_start_combo.pack(fill="x", pady=(0, 20))
        
        # Button
        explore_btn = ctk.CTkButton(
            card_content,
            text="🌐 Explore Reachable",
            font=("Segoe UI", 13, "bold"),
            fg_color=self.COLORS["accent_orange"],
            hover_color="#e55a2b",
            corner_radius=10,
            height=45,
            command=self.handle_view_reachable
        )
        explore_btn.pack(fill="x")
        
        # Results display
        self.reach_result_frame = ctk.CTkFrame(scroll_frame, fg_color=self.COLORS["bg_primary"])
        self.reach_result_frame.pack(fill="both", expand=True, pady=(20, 0))
    
    def create_view_graph_section(self):
        """Create the View Graph section."""
        scroll_frame = ctk.CTkScrollableFrame(
            self.main_content_frame,
            fg_color=self.COLORS["bg_primary"],
            corner_radius=15
        )
        scroll_frame.pack(fill="both", expand=True)
        
        # Title card
        title_card = self.create_card(
            scroll_frame,
            "Campus Network Visualization",
            "View all locations and their connections"
        )
        
        # Locations card
        locations_card = self.create_card(
            scroll_frame,
            f"📍 Locations ({len(self.graph.get_locations())})",
            "All campus locations in the network"
        )
        
        locations = sorted(self.graph.get_locations())
        if locations:
            # Grid layout for locations
            for i, loc in enumerate(locations):
                loc_label = ctk.CTkLabel(
                    locations_card,
                    text=f"• {loc}",
                    font=("Segoe UI", 11),
                    text_color=self.COLORS["accent_green"]
                )
                loc_label.pack(anchor="w", pady=3)
        else:
            empty_label = ctk.CTkLabel(
                locations_card,
                text="No locations added yet",
                font=("Segoe UI", 11),
                text_color=self.COLORS["text_secondary"]
            )
            empty_label.pack(pady=10)
        
        # Connections card
        edges = self.graph.get_edges()
        connections_card = self.create_card(
            scroll_frame,
            f"🔗 Paths ({len(edges)})",
            "All connections between locations"
        )
        
        if edges:
            for loc1, loc2, distance in sorted(edges):
                conn_label = ctk.CTkLabel(
                    connections_card,
                    text=f"• {loc1} ←→ {loc2} ({distance}m)",
                    font=("Segoe UI", 11),
                    text_color=self.COLORS["accent_blue"]
                )
                conn_label.pack(anchor="w", pady=3)
        else:
            empty_label = ctk.CTkLabel(
                connections_card,
                text="No connections yet",
                font=("Segoe UI", 11),
                text_color=self.COLORS["text_secondary"]
            )
            empty_label.pack(pady=10)
    
    def create_interactive_graph_section(self):
        """Create an interactive network graph visualization."""
        # Main container with matplotlib
        container = ctk.CTkFrame(self.main_content_frame, fg_color=self.COLORS["bg_primary"])
        container.pack(fill="both", expand=True)
        
        # Title
        title_frame = ctk.CTkFrame(container, fg_color=self.COLORS["bg_primary"])
        title_frame.pack(fill="x", padx=20, pady=(20, 10))
        
        title_label = ctk.CTkLabel(
            title_frame,
            text="🌐 Interactive Campus Network",
            font=("Segoe UI", 18, "bold"),
            text_color=self.COLORS["text_primary"]
        )
        title_label.pack(anchor="w")
        
        info_label = ctk.CTkLabel(
            title_frame,
            text="Visualize the campus as a connected network • Zoom & Pan with your mouse",
            font=("Segoe UI", 11),
            text_color=self.COLORS["text_secondary"]
        )
        info_label.pack(anchor="w", pady=(5, 0))
        
        # Canvas frame for matplotlib
        canvas_frame = ctk.CTkFrame(container, fg_color=self.COLORS["card_bg"], corner_radius=15)
        canvas_frame.pack(fill="both", expand=True, padx=20, pady=(10, 20))
        
        # Create the figure
        fig = Figure(figsize=(10, 7), dpi=100, facecolor=self.COLORS["card_bg"])
        ax = fig.add_subplot(111)
        
        # Get graph data
        locations = self.graph.get_locations()
        edges = self.graph.get_edges()
        
        if locations:
            # Create networkx graph
            G = nx.Graph()
            
            # Add nodes
            for loc in locations:
                G.add_node(loc)
            
            # Add edges
            for loc1, loc2, distance in edges:
                G.add_edge(loc1, loc2, weight=distance)
            
            # Calculate positions using spring layout
            pos = nx.spring_layout(G, k=2, iterations=50, seed=42)
            
            # Draw edges
            nx.draw_networkx_edges(
                G, pos,
                ax=ax,
                edge_color=self.COLORS["accent_blue"],
                width=2.5,
                alpha=0.7,
                connectionstyle="arc3,rad=0.1"
            )
            
            # Draw nodes
            nx.draw_networkx_nodes(
                G, pos,
                ax=ax,
                node_color=self.COLORS["accent_green"],
                node_size=2000,
                alpha=0.9,
                edgecolors=self.COLORS["accent_yellow"],
                linewidths=3
            )
            
            # Draw labels
            nx.draw_networkx_labels(
                G, pos,
                ax=ax,
                font_size=9,
                font_weight="bold",
                font_color="#000"
            )
            
            # Draw edge labels (distances)
            edge_labels = {(loc1, loc2): f"{distance}m" for loc1, loc2, distance in edges}
            nx.draw_networkx_edge_labels(
                G, pos,
                edge_labels,
                ax=ax,
                font_size=8,
                font_color=self.COLORS["text_secondary"]
            )
        
        ax.set_title(
            f"Campus Network: {len(locations)} Locations, {len(edges)} Pathways",
            fontsize=14,
            fontweight="bold",
            color=self.COLORS["text_primary"],
            pad=20
        )
        ax.axis("off")
        fig.patch.set_facecolor(self.COLORS["card_bg"])
        
        # Embed canvas in tkinter
        canvas = FigureCanvasTkAgg(fig, master=canvas_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)
        
        # Info panel at bottom
        info_frame = ctk.CTkFrame(container, fg_color=self.COLORS["card_bg"], corner_radius=15)
        info_frame.pack(fill="x", padx=20, pady=(0, 20))
        
        info_text = f"""
        📍 Locations: {len(locations)} | 🔗 Pathways: {len(edges)} | 📏 Total Distance: {sum(d for _, _, d in edges)}m
        🎯 Green nodes = Campus locations • Blue edges = Pathways • Numbers = Distance in meters
        """
        
        info_display = ctk.CTkLabel(
            info_frame,
            text=info_text,
            font=("Segoe UI", 11),
            text_color=self.COLORS["text_secondary"],
            justify="left"
        )
        info_display.pack(padx=20, pady=15, anchor="w")
    
    def handle_add_location(self):
        """Handle adding a new location."""
        location = self.add_loc_entry.get().strip()
        
        if not location:
            messagebox.showwarning("Input Error", "Please enter a location name")
            return
        
        if location in self.graph.get_locations():
            messagebox.showwarning("Duplicate", f"Location '{location}' already exists")
            return
        
        self.graph.add_location(location)
        self.add_loc_entry.delete(0, "end")
        self.update_sidebar_status()
        
        # Refresh all comboboxes
        self.refresh_section_data()
        
        # Show success
        messagebox.showinfo("Success", f"✓ Location '{location}' added successfully!")
        
        # Refresh current section
        self.show_section(self.current_section)
    
    def handle_connect_paths(self):
        """Handle connecting two locations."""
        from_loc = self.from_combo.get().strip()
        to_loc = self.to_combo.get().strip()
        distance_str = self.distance_entry.get().strip()
        
        if not from_loc or not to_loc:
            messagebox.showwarning("Input Error", "Please select both locations")
            return
        
        if from_loc == to_loc:
            messagebox.showwarning("Error", "Cannot connect a location to itself")
            return
        
        try:
            distance = float(distance_str) if distance_str else 100.0
            if distance <= 0:
                raise ValueError()
        except ValueError:
            messagebox.showerror("Input Error", "Distance must be a positive number")
            return
        
        self.graph.connect_locations(from_loc, to_loc, distance)
        self.distance_entry.delete(0, "end")
        self.update_sidebar_status()
        
        messagebox.showinfo("Success", f"✓ Connected {from_loc} ←→ {to_loc} ({distance}m)")
        self.show_section(self.current_section)
    
    def handle_find_path(self):
        """Handle finding shortest path."""
        start = self.path_start_combo.get().strip()
        end = self.path_end_combo.get().strip()
        
        if not start or not end:
            messagebox.showwarning("Input Error", "Please select both locations")
            return
        
        # Clear previous results
        for widget in self.path_result_frame.winfo_children():
            widget.destroy()
        
        path, distance = self.graph.find_shortest_path(start, end)
        
        # Display results
        result_card = self.create_card(
            self.path_result_frame,
            "📍 Route Found!" if path else "❌ No Route Found",
            "" if path else f"Cannot reach {end} from {start}"
        )
        
        if path:
            # Path visualization
            path_str = " → ".join(path)
            path_label = ctk.CTkLabel(
                result_card,
                text=path_str,
                font=("Segoe UI", 13, "bold"),
                text_color=self.COLORS["success"],
                wraplength=600,
                justify="left"
            )
            path_label.pack(fill="x", pady=10)
            
            # Distance info
            info_text = f"Distance: {distance}m | Steps: {len(path) - 1}"
            info_label = ctk.CTkLabel(
                result_card,
                text=info_text,
                font=("Segoe UI", 11),
                text_color=self.COLORS["text_secondary"]
            )
            info_label.pack(fill="x", pady=5)
        else:
            error_label = ctk.CTkLabel(
                result_card,
                text="Try connecting more locations!",
                font=("Segoe UI", 11),
                text_color=self.COLORS["error"]
            )
            error_label.pack(pady=10)
    
    def handle_view_reachable(self):
        """Handle viewing reachable locations."""
        start = self.reach_start_combo.get().strip()
        
        if not start:
            messagebox.showwarning("Input Error", "Please select a starting location")
            return
        
        # Clear previous results
        for widget in self.reach_result_frame.winfo_children():
            widget.destroy()
        
        reachable = self.graph.get_reachable_locations(start)
        
        # Display results
        result_card = self.create_card(
            self.reach_result_frame,
            f"🌐 Reachable from {start}",
            f"Total reachable locations: {len(reachable)}"
        )
        
        if reachable:
            for loc in sorted(reachable):
                if loc != start:  # Don't show starting location
                    loc_label = ctk.CTkLabel(
                        result_card,
                        text=f"• {loc}",
                        font=("Segoe UI", 11),
                        text_color=self.COLORS["accent_green"]
                    )
                    loc_label.pack(anchor="w", pady=3)
        else:
            empty_label = ctk.CTkLabel(
                result_card,
                text="No other locations reachable",
                font=("Segoe UI", 11),
                text_color=self.COLORS["text_secondary"]
            )
            empty_label.pack(pady=10)
    
    def update_sidebar_status(self):
        """Update the sidebar status display."""
        locations_count = len(self.graph.get_locations())
        edges_count = len(self.graph.get_edges())
        status_text = f"📍 Locations: {locations_count}\n🔄 Connections: {edges_count}"
        self.status_label.configure(text=status_text)
    
    def refresh_section_data(self):
        """Refresh the combobox values for all sections."""
        locations = self.graph.get_locations()
        for combo in [self.from_combo, self.to_combo, self.path_start_combo, 
                      self.path_end_combo, self.reach_start_combo]:
            combo.configure(values=locations)
    
    def clear_graph(self):
        """Clear all graph data."""
        if messagebox.askyesno("Confirm", "Clear all locations and connections?\nThis cannot be undone."):
            self.graph = CampusGraph()
            self.update_sidebar_status()
            self.show_section("add_location")
            messagebox.showinfo("Cleared", "✓ All data has been cleared")


def main():
    """Initialize and run the application."""
    root = ctk.CTk()
    app = CampusPathFinderApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
