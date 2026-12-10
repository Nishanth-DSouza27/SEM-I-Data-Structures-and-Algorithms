"""
Module: ds/graph.py
Concept: Graph with Adjacency List Representation & Traversals (CLO2)

A Graph G = (V, E) consists of a set of vertices (nodes) representing physical
locations or venues, and edges representing travel routes with distance (in km).

Representation: Adjacency List
Each venue node maintains a linked sequence or list of incident edges.
Compared to an Adjacency Matrix (which takes O(V^2) space), the Adjacency List
takes O(V + E) space, which is optimal for sparse wedding logistics networks.

Traversals Implemented:
1. Breadth-First Search (BFS):
   - Explores neighbor venues level-by-level using our custom linked-list FIFO Queue.
   - Guaranteed to discover the minimum number of hops (route segments) from start.
2. Depth-First Search (DFS):
   - Explores along each branch as deep as possible before backtracking.
   - Demonstrates reachability across the entire vendor and venue network.

Time Complexities:
- Add Vertex: O(1)
- Add Edge: O(1)
- BFS Traversal: O(V + E)
- DFS Traversal: O(V + E)
- Display Adjacency List: O(V + E)
Space Complexity: O(V + E)
"""

from ds.queue_ds import BookingQueue, QueueNode
from ds.expression_stack import ArrayStack


class Graph:
    """
    Custom Graph class representing wedding venue network using an Adjacency List.
    """
    def __init__(self):
        # Dictionary of vertex_name -> metadata dict
        self.nodes = {}
        # Dictionary of vertex_name -> list of edge dicts: {'to': neighbor, 'distance': km, 'route': route_name}
        self.adj_list = {}
        # Step-by-step events of the last BFS/DFS run (used by the animation only)
        self.last_events = []

    def add_node(self, name, category="Venue", description=""):
        """
        Add a new venue or vendor location node to the graph.
        Time Complexity: O(1)
        """
        name = name.strip()
        if not name:
            return False, "Node name cannot be blank."

        if name in self.nodes:
            return False, f"Location '{name}' already exists in the graph."

        self.nodes[name] = {
            'category': category.strip(),
            'description': description.strip()
        }
        self.adj_list[name] = []
        return True, f"Successfully added location '{name}' ({category})."

    def add_edge(self, u, v, distance, route_name="", bidirectional=True):
        """
        Add a travel route (edge) between two locations with distance.
        Time Complexity: O(1)
        
        :param u: Source location name
        :param v: Destination location name
        :param distance: Distance in kilometers (float)
        :param route_name: Highway or street name
        :param bidirectional: If True, adds edge in both directions (undirected)
        """
        u = u.strip()
        v = v.strip()

        if u not in self.nodes:
            return False, f"Origin location '{u}' does not exist."
        if v not in self.nodes:
            return False, f"Destination location '{v}' does not exist."
        if u == v:
            return False, "Self-loop routes are not permitted between the same venue."

        try:
            dist = float(distance)
            if dist <= 0:
                return False, "Route distance must be a positive number."
        except ValueError:
            return False, "Distance must be a valid numeric value."

        # Check for existing edge
        for edge in self.adj_list[u]:
            if edge['to'] == v:
                return False, f"A route from '{u}' to '{v}' already exists."

        # Add u -> v
        self.adj_list[u].append({
            'to': v,
            'distance': dist,
            'route': route_name.strip() or "Standard Route"
        })

        # If bidirectional, add v -> u
        if bidirectional:
            self.adj_list[v].append({
                'to': u,
                'distance': dist,
                'route': route_name.strip() or "Standard Route"
            })

        return True, f"Connected '{u}' and '{v}' with {dist} km route."

    def get_adjacency_list(self):
        """
        Return the complete adjacency list for template presentation.
        """
        formatted = {}
        for node, edges in self.adj_list.items():
            formatted[node] = {
                'metadata': self.nodes.get(node, {}),
                'edges': edges,
                'degree': len(edges)
            }
        return formatted

    def bfs(self, start_node):
        """
        Breadth-First Search (BFS) Traversal starting from start_node.
        Uses our custom FIFO Queue to process vertices in level-order.
        
        :param start_node: Starting venue name
        :return: (visiting_order, levels_map, trace_steps, reachable_count)
        """
        start_node = start_node.strip()
        self.last_events = []
        events = self.last_events
        if start_node not in self.nodes:
            return [], {}, [], 0

        visited = set()
        visiting_order = []
        levels = {}
        trace_steps = []
        step_counter = 1

        # We use our custom FIFO Queue class
        queue = BookingQueue()

        # Enqueue start node (level 0)
        visited.add(start_node)
        levels[start_node] = 0
        queue.enqueue({'node_name': start_node, 'level': 0, 'from_node': 'START'})
        events.append({'k': 'add', 'node': start_node, 'from': None,
                       'frontier': [i['node_name'] for i in queue.to_list()]})

        trace_steps.append({
            'step': step_counter,
            'action': f"Enqueued start node '{start_node}' into FIFO Queue at level 0.",
            'queue_snapshot': [item['node_name'] for item in queue.to_list()],
            'visited_set': list(visited)
        })
        step_counter += 1

        while not queue.is_empty():
            curr_data, _ = queue.dequeue()
            curr_node = curr_data['node_name']
            curr_level = curr_data['level']
            events.append({'k': 'visit', 'node': curr_node,
                           'from': None if curr_data['from_node'] == 'START' else curr_data['from_node'],
                           'frontier': [i['node_name'] for i in queue.to_list()]})
            visiting_order.append({
                'name': curr_node,
                'level': curr_level,
                'category': self.nodes[curr_node].get('category', 'Venue'),
                'description': self.nodes[curr_node].get('description', '')
            })

            # Inspect all adjacent neighbors
            for edge in self.adj_list.get(curr_node, []):
                neighbor = edge['to']
                if neighbor not in visited:
                    visited.add(neighbor)
                    levels[neighbor] = curr_level + 1
                    queue.enqueue({
                        'node_name': neighbor,
                        'level': curr_level + 1,
                        'from_node': curr_node
                    })
                    events.append({'k': 'add', 'node': neighbor, 'from': curr_node,
                                   'frontier': [i['node_name'] for i in queue.to_list()]})
                    trace_steps.append({
                        'step': step_counter,
                        'action': f"Discovered unvisited neighbor '{neighbor}' via '{curr_node}' (Distance: {edge['distance']} km). Enqueued.",
                        'queue_snapshot': [item['node_name'] for item in queue.to_list()],
                        'visited_set': list(visited)
                    })
                    step_counter += 1

        return visiting_order, levels, trace_steps, len(visiting_order)

    def dfs(self, start_node):
        """
        Depth-First Search (DFS) Traversal starting from start_node.
        Uses our custom Stack class to explore branches deeply before backtracking.
        
        :param start_node: Starting venue name
        :return: (visiting_order, trace_steps, reachable_count)
        """
        start_node = start_node.strip()
        self.last_events = []
        events = self.last_events
        pushed_by = {}
        if start_node not in self.nodes:
            return [], [], 0

        visited = set()
        visiting_order = []
        trace_steps = []
        step_counter = 1

        # Use our custom Stack
        stack = ArrayStack()
        stack.push(start_node)
        events.append({'k': 'add', 'node': start_node, 'from': None, 'frontier': stack.get_elements()})

        trace_steps.append({
            'step': step_counter,
            'action': f"Pushed start node '{start_node}' onto DFS Stack.",
            'stack_snapshot': stack.get_elements(),
            'visited_set': list(visited)
        })
        step_counter += 1

        while not stack.is_empty():
            curr_node = stack.pop()
            if curr_node in visited:
                events.append({'k': 'skip', 'node': curr_node, 'from': None, 'frontier': stack.get_elements()})

            if curr_node not in visited:
                visited.add(curr_node)
                events.append({'k': 'visit', 'node': curr_node, 'from': pushed_by.get(curr_node),
                               'frontier': stack.get_elements()})
                visiting_order.append({
                    'name': curr_node,
                    'category': self.nodes[curr_node].get('category', 'Venue'),
                    'description': self.nodes[curr_node].get('description', '')
                })

                trace_steps.append({
                    'step': step_counter,
                    'action': f"Popped '{curr_node}' from stack and marked VISITED.",
                    'stack_snapshot': stack.get_elements(),
                    'visited_set': list(visited)
                })
                step_counter += 1

                # Push unvisited neighbors onto stack (in reverse order for natural ordering)
                for edge in reversed(self.adj_list.get(curr_node, [])):
                    neighbor = edge['to']
                    if neighbor not in visited:
                        stack.push(neighbor)
                        pushed_by[neighbor] = curr_node
                        events.append({'k': 'add', 'node': neighbor, 'from': curr_node,
                                       'frontier': stack.get_elements()})
                        trace_steps.append({
                            'step': step_counter,
                            'action': f"Pushed unvisited neighbor '{neighbor}' onto DFS Stack.",
                            'stack_snapshot': stack.get_elements(),
                            'visited_set': list(visited)
                        })
                        step_counter += 1

        return visiting_order, trace_steps, len(visiting_order)

    def load_sample_logistics_network(self):
        """Pre-populate a realistic wedding vendor and venue location network."""
        self.nodes.clear()
        self.adj_list.clear()

        # Add Nodes
        self.add_node("Grand Palace Hall", "Main Venue", "Historic ballroom hosting main wedding rites and dinner")
        self.add_node("Royal Orchid Hotel", "Lodging", "Luxury accommodations reserved for family and out-of-town guests")
        self.add_node("City International Airport", "Transit Hub", "Airport terminal for guest arrivals and VIP pickups")
        self.add_node("Blossom Decorators Studio", "Vendor", "Floral arrangements, stage design, and mandap setup")
        self.add_node("Gourmet Feast Catering HQ", "Vendor", "Central banquet kitchen and mobile catering fleet")
        self.add_node("Sunset Beachfront Garden", "Secondary Venue", "Ocean-view lawns for pre-wedding cocktails and photoshoot")

        # Add Edges (Distances in km)
        self.add_edge("City International Airport", "Royal Orchid Hotel", 18.5, "Airport Expressway")
        self.add_edge("Royal Orchid Hotel", "Grand Palace Hall", 6.2, "Grand Boulevard")
        self.add_edge("Grand Palace Hall", "Blossom Decorators Studio", 4.0, "Artisan Avenue")
        self.add_edge("Grand Palace Hall", "Gourmet Feast Catering HQ", 7.8, "Heritage Parkway")
        self.add_edge("Royal Orchid Hotel", "Sunset Beachfront Garden", 12.0, "Coastal Highway")
        self.add_edge("Grand Palace Hall", "Sunset Beachfront Garden", 9.5, "Marine Drive")
        self.add_edge("Gourmet Feast Catering HQ", "Sunset Beachfront Garden", 14.2, "Bypass Road")
