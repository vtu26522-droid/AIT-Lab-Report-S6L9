import random

def calculate_distance(tour, distance_matrix):
    """Calculates the total distance of a given tour."""
    total_dist = 0
    num_cities = len(tour)
    for i in range(num_cities):
        city1 = tour[i]
        city2 = tour[(i + 1) % num_cities]  # Connect last city back to first
        total_dist += distance_matrix[city1][city2]
    return total_dist

def generate_neighbors(current_tour):
    """Generates neighboring tours using 2-opt swaps."""
    neighbors = []
    num_cities = len(current_tour)
    for i in range(num_cities - 1):
        for j in range(i + 1, num_cities):
            new_tour = list(current_tour)
            # Perform 2-opt swap
            new_tour[i:j+1] = new_tour[i:j+1][::-1]
            neighbors.append(new_tour)
    return neighbors

def hill_climbing_tsp(distance_matrix):
    num_cities = len(distance_matrix)
    
    # Initial random tour
    current_tour = list(range(num_cities))
    random.shuffle(current_tour)
    current_distance = calculate_distance(current_tour, distance_matrix)
    
    while True:
        best_neighbor_tour = None
        best_neighbor_distance = float('inf')
        
        neighbors = generate_neighbors(current_tour)
        
        for neighbor_tour in neighbors:
            neighbor_distance = calculate_distance(neighbor_tour, distance_matrix)
            if neighbor_distance < best_neighbor_distance:
                best_neighbor_distance = neighbor_distance
                best_neighbor_tour = neighbor_tour
        
        if best_neighbor_distance < current_distance:
            current_tour = best_neighbor_tour
            current_distance = best_neighbor_distance
        else:
            # No better neighbor found, reached local optimum
            break
            
    return current_tour, current_distance

 Example Usage:
 distance_matrix = [[0, 10, 15, 20],
                    [10, 0, 35, 25],
                    [15, 35, 0, 30],
                    [20, 25, 30, 0]]
 best_tour, min_distance = hill_climbing_tsp(distance_matrix)
 print(f"Best tour found: {best_tour}")
 print(f"Minimum distance: {min_distance}")
