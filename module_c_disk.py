from utils import get_int, get_int_list

def run_fcfs(head, queue):
    order = []
    curr = head
    movement = 0
    for req in queue:
        movement += abs(req - curr)
        curr = req
        order.append(req)
    return order, movement

def run_sstf(head, queue):
    pending = list(queue)
    order = []
    curr = head
    movement = 0
    while pending:
        nearest = min(pending, key=lambda r: (abs(r - curr), r))
        movement += abs(nearest - curr)
        curr = nearest
        order.append(nearest)
        pending.remove(nearest)
    return order, movement

def run_scan(head, queue, disk_size, direction):
    left = sorted([r for r in queue if r < head], reverse=True)
    right = sorted([r for r in queue if r >= head])
    order = []
    curr = head
    movement = 0

    if direction == "left":  # Moving toward 0
        for r in left:
            movement += abs(r - curr)
            curr = r
            order.append(r)
        if right:
            movement += abs(0 - curr)
            curr = 0
            order.append(0)
            for r in right:
                movement += abs(r - curr)
                curr = r
                order.append(r)
    else:  # Moving toward disk_size - 1
        for r in right:
            movement += abs(r - curr)
            curr = r
            order.append(r)
        if left:
            end_cyl = disk_size - 1
            movement += abs(end_cyl - curr)
            curr = end_cyl
            order.append(end_cyl)
            for r in left:
                movement += abs(r - curr)
                curr = r
                order.append(r)

    return order, movement

def run_module_c():
    print("\n--- MODULE C: DEVICE MANAGER (DISK SCHEDULING) ---")
    disk_size = get_int("Enter total disk cylinders (e.g., 200 for 0-199): ", 2)
    head = get_int(f"Enter initial head position (0-{disk_size-1}): ", 0, disk_size - 1)
    queue = get_int_list("Enter request queue (space-separated): ", 0)
    if any(r >= disk_size for r in queue):
        print(f"Error: All requests must be < {disk_size}.")
        return

    print("Initial SCAN direction: 1. Toward 0 (Left)  2. Toward Max (Right)")
    direction = "left" if get_int("Choice: ", 1, 2) == 1 else "right"

    results = {}
    results["FCFS"] = run_fcfs(head, queue)
    results["SSTF"] = run_sstf(head, queue)
    results[f"SCAN ({direction})"] = run_scan(head, queue, disk_size, direction)

    print("\n=== DISK SCHEDULING RESULTS ===")
    for name, (order, move) in results.items():
        print(f"\nAlgorithm: {name}")
        print(f"Service Order: {' -> '.join(map(str, order))}")
        print(f"Total Head Movement: {move} cylinders")

    best = min(results.items(), key=lambda x: x[1][1])
    print(f"\nBest Algorithm (Lowest Movement): {best[0]} ({best[1][1]} cylinders)")