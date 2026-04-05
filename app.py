# app.py
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import heapq
import os

app = Flask(__name__)
CORS(app) # Enables Cross-Origin Resource Sharing for local or decoupled deployment

@app.route('/')
def home():
    # Production-ready path for serverless environments (Vercel/Lambda)
    # This ensures index.html is found regardless of the working directory.
    return send_file(os.path.join(os.path.dirname(__file__), 'index.html'))

@app.route('/solve', methods=['POST'])
def solve_mst():
    """
    Core Mathematical Logic (DMS Implementation): Prim's Algorithm
    This endpoint calculates the Minimum Spanning Tree for the provided graph.
    Time Complexity: O(E log V)
    """
    data = request.json
    nodes = data.get('nodes', [])
    edges = data.get('edges', [])
    
    if not nodes:
        return jsonify({"error": "No nodes provided"}), 400
        
    # Build Adjacency List for the undirected graph
    adj = {node: [] for node in nodes}
    for e in edges:
        u, v, w = e['source'], e['target'], e['weight']
        adj[u].append((w, v, e.get('id')))
        adj[v].append((w, u, e.get('id')))
        
    # Start Prim's Algorithm from arbitrary node (first node in the list)
    start_node = nodes[0]
    visited = set([start_node])
    
    # Priority queue to hold candidate edges, implementing the Greedy Choice
    # Format: (weight, from_node, to_node, edge_id)
    min_heap = []
    for w, v, eid in adj[start_node]:
        heapq.heappush(min_heap, (w, start_node, v, eid))
        
    mst_edges = []
    total_cost = 0
    total_possible_cost = sum(e['weight'] for e in edges)
    
    # Extract the minimum weight edge that connects to an unvisited node
    while min_heap and len(visited) < len(nodes):
        w, u, v, eid = heapq.heappop(min_heap)
        
        # Greedy Property: Only process if it reaches an unvisited node
        if v not in visited:
            visited.add(v)
            mst_edges.append(eid)
            total_cost += w
            
            # Add all edges going out of the newly visited node to the priority queue
            for next_w, next_v, next_eid in adj[v]:
                if next_v not in visited:
                    heapq.heappush(min_heap, (next_w, v, next_v, next_eid))
                    
    length_saved = total_possible_cost - total_cost
                    
    return jsonify({
        "mst_edges": mst_edges, 
        "total_cost": total_cost,
        "length_saved": length_saved
    })

if __name__ == '__main__':
    # Production-ready port assignment
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
