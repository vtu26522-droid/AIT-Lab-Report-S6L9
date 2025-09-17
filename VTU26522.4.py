function A*(start, goal)
    openSet := {start}
    cameFrom := empty map

    gScore := map with default value infinity
    gScore[start] := 0

    fScore := map with default value infinity
    fScore[start] := heuristic(start, goal)

    while openSet is not empty
        current := node in openSet with lowest fScore[]

        if current == goal
            return reconstruct_path(cameFrom, current)

        openSet.remove(current)
        for each neighbor of current
            tentative_gScore := gScore[current] + dist_between(current, neighbor)
            if tentative_gScore < gScore[neighbor]
                cameFrom[neighbor] := current
                gScore[neighbor] := tentative_gScore
                fScore[neighbor] := gScore[neighbor] + heuristic(neighbor, goal)
                if neighbor not in openSet
                    openSet.add(neighbor)

    return failure
