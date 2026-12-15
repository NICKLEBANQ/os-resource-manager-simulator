import copy
from utils import get_int, get_int_list

def is_safe_state(avail, alloc, need):
    n = len(alloc)
    m = len(avail)
    work = list(avail)
    finish = [False] * n
    safe_seq = []

    while len(safe_seq) < n:
        progressed = False
        for i in range(n):
            if not finish[i] and all(need[i][j] <= work[j] for j in range(m)):
                for j in range(m):
                    work[j] += alloc[i][j]
                finish[i] = True
                safe_seq.append(f"P{i}")
                progressed = True
        if not progressed:
            return False, []
    return True, safe_seq

def run_module_e():
    print("\n--- MODULE E: DEADLOCK MANAGER (BANKER'S ALGORITHM) ---")
    n = get_int("Number of processes: ", 1)
    m = get_int("Number of resource types: ", 1)

    avail = get_int_list(f"Enter Available vector ({m} integers): ", 0, exact_len=m)

    alloc = []
    print("\nEnter Allocation Matrix:")
    for i in range(n):
        alloc.append(get_int_list(f"P{i} Allocation ({m} integers): ", 0, exact_len=m))

    max_mat = []
    print("\nEnter Max Matrix:")
    for i in range(n):
        row = get_int_list(f"P{i} Max ({m} integers): ", 0, exact_len=m)
        if any(row[j] < alloc[i][j] for j in range(m)):
            print("Error: Max cannot be less than Allocation. Restarting Module E.")
            return
        max_mat.append(row)

    need = [[max_mat[i][j] - alloc[i][j] for j in range(m)] for i in range(n)]

    print("\n=== COMPUTED NEED MATRIX ===")
    for i in range(n):
        print(f"P{i}: {need[i]}")

    safe, seq = is_safe_state(avail, alloc, need)
    if safe:
        print(f"\nSystem is in a SAFE state.\nSafe Sequence: {' -> '.join(seq)}")
    else:
        print("\nSystem is in an UNSAFE state (No safe sequence exists).")
        return

    # Resource Request Test
    print("\nTest a Resource Request? (1 = Yes, 0 = No)")
    if get_int("Choice: ", 0, 1) == 1:
        pid = get_int(f"Requesting Process ID (0 to {n-1}): ", 0, n - 1)
        req = get_int_list(f"Request vector for P{pid} ({m} integers): ", 0, exact_len=m)

        if any(req[j] > need[pid][j] for j in range(m)):
            print("DENIED: Request exceeds process's maximum claimed Need.")
            return
        if any(req[j] > avail[j] for j in range(m)):
            print("DENIED (Must Wait): Request exceeds currently Available resources.")
            return

        test_avail = [avail[j] - req[j] for j in range(m)]
        test_alloc = copy.deepcopy(alloc)
        test_need = copy.deepcopy(need)
        for j in range(m):
            test_alloc[pid][j] += req[j]
            test_need[pid][j] -= req[j]

        req_safe, req_seq = is_safe_state(test_avail, test_alloc, test_need)
        if req_safe:
            print(f"GRANTED: System remains SAFE.\nNew Safe Sequence: {' -> '.join(req_seq)}")
        else:
            print("DENIED: Granting request leads to an UNSAFE state.")