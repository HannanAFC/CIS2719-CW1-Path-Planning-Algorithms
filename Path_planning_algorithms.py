def dijkstra(graph, start, end):
	visited_nodes   = []
	unvisited_nodes = []

	#initially add all the nodes as unvisited
	for node in graph:
		unvisited_nodes.append(node)

	#Add all nodes to distance dictionary with infinite distances
	distances = { node: float('inf') for node in unvisited_nodes }

	#previous will store the previous node for each node, initially unknown
	previous  = { node: None for node in graph }

	#make current node equal to start node for initialisation
	current_node_key = start

	#end loop onces all nodes are visited
	while len(unvisited_nodes) > 0:
		#if current node is start node, make it's distance equal to 0
		if current_node_key == start:
			distances[start] = 0
		#loop through neighbors
		for neighbor in graph[current_node_key]:
			#calculate distance from start node to neighbor
			distance_to_current_node   = distances[current_node_key]
			total_distance_to_neighbor = distance_to_current_node + neighbor[1]
			#if new distance is lower than stored distance, update stored distance and make previous of neighbor equal to current node
			if total_distance_to_neighbor < distances[neighbor[0]]:
				previous[neighbor[0]]  = current_node_key
				distances[neighbor[0]] = total_distance_to_neighbor
		#once looped through neigbors remove from unvisited and add to visited
		unvisited_nodes.remove(current_node_key)
		visited_nodes.append(current_node_key)

		#find next node unvisited node with shortest difference and assign to current_node_key -> onto next iteration
		shortest_distance = float('inf')
		shortest_node_key = None
		for unvisited_node in unvisited_nodes:
			if distances[unvisited_node] < shortest_distance:
				shortest_distance = distances[unvisited_node]
				shortest_node_key = unvisited_node
		current_node_key = shortest_node_key

	#once all nodes are visited get shortest path of end node by going through all the previous nodes
	path    = []
	current = end
	while current is not None:
		path.append(current)
		current = previous[current]
	path.reverse()

	return distances[end], path

def astar(graph, heuristic, start, end):
	visited_nodes = []
	unvisited_nodes = []

	for node in graph:
		unvisited_nodes.append(node)

	#separate physical and combined distances dictionaries
	distances = {node: float('inf') for node in unvisited_nodes}
	heuristic_distances = {node: float('inf') for node in unvisited_nodes}
	previous = {node: None for node in graph}

	current_node_key = start

	found = False

	#only iterate until found is true
	while not found:
		if current_node_key == start:
			distances[start] = 0
			heuristic_distances[start] = 0 + heuristic[current_node_key]
		for neighbor in graph[current_node_key]:
			distance_to_current_node = distances[current_node_key]
			total_distance_to_neighbor = distance_to_current_node + neighbor[1] + heuristic[neighbor[0]]
			if total_distance_to_neighbor < distances[neighbor[0]]:
				previous[neighbor[0]] = current_node_key
				distances[neighbor[0]] = total_distance_to_neighbor - heuristic[neighbor[0]]
				heuristic_distances[neighbor[0]] = total_distance_to_neighbor
		unvisited_nodes.remove(current_node_key)
		visited_nodes.append(current_node_key)

		shortest_distance = float('inf')
		shortest_node_key = None
		for unvisited_node in unvisited_nodes:
			if heuristic_distances[unvisited_node] < shortest_distance:
				shortest_distance = heuristic_distances[unvisited_node]
				shortest_node_key = unvisited_node
		current_node_key = shortest_node_key

		#overall same dijkstra, except when next node to visit is the goal node, end the loop
		if current_node_key == end:
			found = True

	path = []
	current = end
	
	while current is not None:
		path.append(current)
		current = previous[current]
	path.reverse()

	return distances[end], path

if __name__ == "__main__":
	graph = {
		'A': [('F', 4), ('S', 1), ('X', 10)],
		'B': [('S', 2), ('D', 5), ('E', 5)],
		'C': [('S', 1), ('D', 3), ('X', 4)],
		'D': [('X', 2), ('C', 3), ('B', 5), ('E', 12)],
		'E': [('B', 5), ('D', 12)],
		'F': [('A', 4), ('X', 4)],
		'S': [('A', 1), ('B', 2), ('C', 1)],
		'X': [('F', 4), ('A', 10), ('C', 4), ('D', 2)]
	}

	heuristic = {
		'A': 5,
		'B': 4,
		'C': 2,
		'D': 6,
		'E': 5,
		'F': 1,
		'S': 3,
		'X': 0
	}

	start_node = 'A'
	goal_node = 'X'
	distance, path = dijkstra(graph, start_node, goal_node)
	print(f'Distance: {distance} - Path: {path}')

	distance, path = astar(graph, heuristic, start_node, goal_node)
	print(f'Distance: {distance} - Path: {path}')