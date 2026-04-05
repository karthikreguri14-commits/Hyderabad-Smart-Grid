# MARWADI UNIVERSITY
## Faculty of Technology - Department of AI, ML & DS
### PROJECT REPORT: Hyderabad Smart-Grid Optimizer

---

**Title of the Project:** Hyderabad Smart-Grid Infrastructure Optimizer using Graph Theory  
**Semester:** IV  
**Branch:** CSE-AI / CSE-AI & ML / CSE-AI & DS  
**Academic Year:** 2025-26  

---

### ABSTRACT
This project solves the complex logistical challenge of laying urban infrastructure (such as fiber-optic cables or power grids) across major city hubs with maximum cost-efficiency. Connecting every metropolitan hub to one another creates massive physical redundancies and wastes millions of rupees in raw materials. Utilizing Graph Theory, specifically Prim’s Algorithm, this project mathematically determines the Minimum Spanning Tree (MST)—the absolute shortest continuous network required to ensure every hub is connected without any closed loops. The solution was built as a full-stack interactive web application using a Python/Flask backend for priority-queue calculations ($O(E \log V)$) and a Cytoscape.js frontend for dynamic, geographical visualization. The resulting system successfully reduces dense, overlapping infrastructure matrices into an optimal, production-ready grid design, saving substantial cabling distance.

---

### 1. INTRODUCTION
The introduction sets the context for the project. It provides background information on the topic, identifies the problem being addressed, and states the objectives of the project.

**1.1 Problem Statement**  
As Hyderabad rapidly expands, the physical routing of smart infrastructure (5G networks, water pipelines, high-tension electrical wires) between major hubs like HITEC-City, Gachibowli, and Charminar is incredibly expensive. Digging and laying cables costs thousands of dollars per kilometer. Randomly or fully connecting these districts results in overlapping networks that waste taxpayer funds.

**1.2 Objectives**  
1. To model the geography of Hyderabad's major districts as mathematical vertices.
2. To assign real-world cabling distances (KM) as weighted edges between these vertices.
3. To develop a mathematical engine that calculates the Minimum Spanning Tree (MST).
4. To provide a highly interactive, visual web dashboard for urban planners to simulate and download grid construction contracts.

**1.3 Scope of the Project**  
This project focuses explicitly on the optimization of fixed physical paths between 7 predefined static hubs. It calculates the theoretical minimum connection network. Dynamic live-traffic alterations and real-time underground obstruction detection are excluded from this baseline scope.

**1.4 Organization of the Report**  
Section 2 details the background and technologies used. Section 3 outlines the literature review on spanning trees. Section 4 delves into the project methodology and system visualization. Section 5 breaks down the Python codebase, followed by Team Contributions in Section 6 and the final Conclusion in Section 7.

---

### 2. BACKGROUND

**2.1 Key Concepts and Definitions**  
* **Graph:** A mathematical structure amounting to a set of objects in which some pairs of objects are connected.
* **Vertex (Node):** A fundamental unit of a graph (In this project, a city hub like "Secunderabad").
* **Edge:** A line connecting two vertices, representing the road/cable between them.
* **Minimum Spanning Tree (MST):** A subset of the edges of a connected, edge-weighted undirected graph that connects all vertices together, without any cycles and with the minimum possible total edge weight.

**2.2 Theoretical Framework**  
This project utilizes Prim's Algorithm, a greedy algorithm that finds an MST for a weighted undirected graph. From an arbitrary starting vertex, it continuously adds the cheapest possible connection from the growing tree to a vertex not yet in the tree, guaranteeing a globally optimal network geometry.

**2.3 Technologies / Tools Used**  
* **Python & Flask:** Selected for the backend due to Python's robust `heapq` library which allows for hyper-fast priority queue operations necessary for Prim's Algorithm.
* **Cytoscape.js:** Selected for the frontend because it is the industry standard for visualizing highly complex, animated graph theory models directly in the browser.
* **Vanilla HTML5/CSS3:** Used to design the Cyberpunk-aesthetic UI without the heavy overhead of external libraries.

---

### 3. LITERATURE REVIEW
Theoretical foundations for this project rely heavily on classical algorithms and modern web visualization paradigms:
* **[Jarník, V. (1930) & Prim, R. C. (1957)]** – *Shortest Connection Networks and Some Generalizations*: The foundational mathematics behind the Greedy Algorithm used in this project to resolve the MST from dense graphs.
* **[Cytoscape Consortium (2016)]** – *Cytoscape.js: A Graph Theory Library for Visualisation and Analysis*: Literature detailing the rendering engine utilized in our frontend to visually simulate the infrastructure nodes dynamically.

**Summary:** The literature confirms that while Prim's Algorithm is mathematically proven, visualizing it dynamically for real-time urban planning on a modern web stack bridges the gap between discrete mathematics and practical civil engineering software. This project successfully addresses that gap.

---

### 4. PROJECT DESCRIPTION
**4.1 Methodology**  
Phase 1: Geographic parsing of 7 major Hyderabad Hubs (Charminar, HITEC-City, etc.).
Phase 2: Mathematical modeling using undirected weighted graphs.
Phase 3: Backend calculation utilizing Prim's Algorithm via a Min-Priority Queue.
Phase 4: Frontend rendering using Cytoscape.js for interactive MST visualization.

**4.2 Implementation / System Design**  
* **Architecture:** Client-Server Model.
* **Frontend:** A responsive web application managing state and user triggers. 
* **Backend:** When optimization is requested, the Python server calculates the cheapest mathematical routes, determines the "Total Cables Saved," and returns the optimal edge IDs.

**4.3 Results / Analysis**  
The algorithm successfully limits a dense, overlapping network grid of Hyderabad down to its absolute bare minimum structure. 
* **Data Output:** Calculates the explicit Kilometers of cable saved compared to a fully connected network, verifying the theoretical cost-efficiency.

**4.4 Applications**  
* **Telecommunications:** Telecom companies can use this exact model to lay down fiber cables with zero redundant underground loops.
* **Power Distribution:** State electricity boards can optimize high-voltage transmission lines to minimize voltage drop over distance.

**4.5 Limitations and Future Work**  
* **Limitations:** The vertex coordinates remain static.
* **Future Work:** Integrate with Google Maps APIs to generate real-time shortest paths taking live traffic density into account.

---

### 5. CODE / TECHNICAL IMPLEMENTATION
**5.1 Program Structure**  
* `app.py` – Core backend logic representing Prim's Algorithm solver.
* `index.html` – UI and JavaScript Cytoscape data arrays.

**5.2 Code Explanation**  
```python
# The Core MST Logic (app.py)
def solve_mst(nodes, edges):
    adj = {node: [] for node in nodes}
    for edge in edges:
        adj[edge['source']].append((edge['weight'], edge['target'], edge['id']))
        adj[edge['target']].append((edge['weight'], edge['source'], edge['id']))
    
    mst_edges = []
    visited = set([nodes[0]]) 
    pq = [(weight, target, edge_id) for weight, target, edge_id in adj[nodes[0]]]
    heapq.heapify(pq)
    
    while pq and len(visited) < len(nodes):
        weight, target, edge_id = heapq.heappop(pq)
        if target not in visited:
            visited.add(target)
            mst_edges.append(edge_id)
            for nw, nt, nid in adj[target]:
                if nt not in visited:
                    heapq.heappush(pq, (nw, nt, nid))
```
*Explanation:* The usage of `heappop` and `heappush` mathematically ensures the algorithm grabs the cheapest adjacent edge in strictly $O(E \log V)$ time.

**5.3 Input and Output**  
* **Input:** A raw JSON array containing unoptimized edges (e.g. `source: Charminar, target: Banjara_Hills, weight: 9`).
* **Output:** A JSON array of valid `mst_edges` that forms the minimum spanning tree.

**5.4 Output Explanation**  
The returned optimal edges trigger CSS transition classes in Cytoscape.js, illuminating the winning network routes in cyan while leaving redundant routes darkened.

---

### 6. TEAM CONTRIBUTION
(Fill in your respective tasks - Example:)
* **Student 1:** Programmed Python Backend, Flask APIs, and Prim's Logic.
* **Student 2:** Developed Cytoscape.js modeling and CSS layout.
* **Student 3:** Configured local routing, deployment, and testing.

---

### 7. CONCLUSION
In conclusion, the *Hyderabad Smart-Grid* project successfully bridged the gap between theoretical computing and practical engineering. The implementation of Prim's Algorithm via a Python priority queue demonstrated how large-scale infrastructure routing could be optimized instantly. The interactive visualization successfully proves that complex math logic can be wrapped into accessible tools for municipal authorities.

### 8. REFERENCES
[1] V. Jarník, "O jistém problému minimálním," *Práce Moravské Přírodovědecké Společnosti*, vol. 6, no. 4, pp. 57–63, 1930.  
[2] R. C. Prim, "Shortest connection networks and some generalizations," *Bell System Technical Journal*, vol. 36, no. 6, pp. 1389–1401, 1957.  
[3] Cytoscape Consortium. (2026). *Cytoscape.js Documentation*. [Online]. Available: https://js.cytoscape.org/  
