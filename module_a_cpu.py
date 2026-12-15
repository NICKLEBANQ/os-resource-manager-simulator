import copy
from collections import deque
from utils import get_int, get_nonempty_str, load_csv_rows

def input_processes():
    print("\n1. Keyboard Input  2. Load from CSV (format: PID,Arrival,Burst,Priority)")
    choice = get_int("Select input method: ", 1, 2)
    processes = []
    if choice == 1:
        n = get_int("Number of processes: ", 1)
        for i in range(n):
            print(f"--- Process {i+1} ---")
            pid = get_nonempty_str("Process ID (e.g., P1): ")
            arr = get_int("Arrival Time: ", 0)
            burst = get_int("Burst Time: ", 1)
            prio = get_int("Priority (lower number = higher priority): ", 0)
            processes.append({"pid": pid, "arrival": arr, "burst": burst, "priority": prio})
    else:
        path = get_nonempty_str("Enter CSV path (e.g., data/sample_cpu.csv): ")
        rows = load_csv_rows(path)
        if not rows:
            return []
        try:
            for r in rows:
                if r[0].lower() == "pid":
                    continue
                processes.append({
                    "pid": r[0],
                    "arrival": int(r[1]),
                    "burst": int(r[2]),
                    "priority": int(r[3]) if len(r) > 3 else 0
                })
        except (ValueError, IndexError):
            print("Error: Malformed CSV row. Expected: PID,Arrival,Burst,Priority")
            return []
    return processes

def run_non_preemptive(procs, mode="FCFS"):
    procs = copy.deepcopy(procs)
    n = len(procs)
    completed = 0
    time = 0
    gantt = []
    visited = [False] * n

    while completed < n:
        candidates = [i for i in range(n) if not visited[i] and procs[i]["arrival"] <= time]
        if not candidates:
            next_arr = min(procs[i]["arrival"] for i in range(n) if not visited[i])
            gantt.append(("IDLE", time, next_arr))
            time = next_arr
            continue

        if mode == "FCFS":
            idx = min(candidates, key=lambda i: (procs[i]["arrival"], i))
        elif mode == "SJN":
            idx = min(candidates, key=lambda i: (procs[i]["burst"], procs[i]["arrival"], i))
        elif mode == "PRIORITY":
            idx = min(candidates, key=lambda i: (procs[i]["priority"], procs[i]["arrival"], i))

        start = time
        time += procs[idx]["burst"]
        procs[idx]["completion"] = time
        procs[idx]["turnaround"] = time - procs[idx]["arrival"]
        procs[idx]["waiting"] = procs[idx]["turnaround"] - procs[idx]["burst"]
        visited[idx] = True
        completed += 1
        gantt.append((procs[idx]["pid"], start, time))

    return procs, gantt

def run_round_robin(procs, quantum):
    procs = copy.deepcopy(procs)
    n = len(procs)
    for i, p in enumerate(procs):
        p["rem"] = p["burst"]
        p["idx"] = i

    order = sorted(range(n), key=lambda i: (procs[i]["arrival"], i))
    ready = deque()
    gantt = []
    time = 0
    next_idx = 0
    completed = 0

    while completed < n:
        while next_idx < n and procs[order[next_idx]]["arrival"] <= time:
            ready.append(order[next_idx])
            next_idx += 1

        if not ready:
            next_arr = procs[order[next_idx]]["arrival"]
            gantt.append(("IDLE", time, next_arr))
            time = next_arr
            continue

        curr = ready.popleft()
        run_time = min(quantum, procs[curr]["rem"])
        start = time
        time += run_time
        procs[curr]["rem"] -= run_time
        gantt.append((procs[curr]["pid"], start, time))

        while next_idx < n and procs[order[next_idx]]["arrival"] <= time:
            ready.append(order[next_idx])
            next_idx += 1

        if procs[curr]["rem"] > 0:
            ready.append(curr)
        else:
            procs[curr]["completion"] = time
            procs[curr]["turnaround"] = time - procs[curr]["arrival"]
            procs[curr]["waiting"] = procs[curr]["turnaround"] - procs[curr]["burst"]
            completed += 1

    return procs, gantt

def display_schedule(name, procs, gantt):
    print(f"\n=== {name} ===")
    gantt_str = " | ".join(f"{pid} ({s}-{e})" for pid, s, e in gantt)
    print(f"Gantt Chart: {gantt_str}")
    print(f"{'PID':<6} {'Arr':<6} {'Burst':<6} {'Prio':<6} {'Comp':<6} {'TAT':<6} {'Wait':<6}")
    for p in procs:
        print(f"{p['pid']:<6} {p['arrival']:<6} {p['burst']:<6} {p['priority']:<6} "
              f"{p['completion']:<6} {p['turnaround']:<6} {p['waiting']:<6}")
    avg_tat = sum(p["turnaround"] for p in procs) / len(procs)
    avg_wt = sum(p["waiting"] for p in procs) / len(procs)
    print(f"Average Turnaround Time: {avg_tat:.2f} | Average Waiting Time: {avg_wt:.2f}")
    return avg_tat, avg_wt

def run_module_a():
    procs = input_processes()
    if not procs:
        return
    quantum = get_int("Enter Round Robin Time Quantum: ", 1)

    results = {}
    for algo in ["FCFS", "SJN", "PRIORITY"]:
        res_procs, gantt = run_non_preemptive(procs, algo)
        avg_tat, avg_wt = display_schedule(algo, res_procs, gantt)
        results[algo] = (avg_tat, avg_wt)

    rr_procs, rr_gantt = run_round_robin(procs, quantum)
    avg_tat, avg_wt = display_schedule(f"Round Robin (Q={quantum})", rr_procs, rr_gantt)
    results[f"Round Robin (Q={quantum})"] = (avg_tat, avg_wt)

    print("\n=== SIDE-BY-SIDE COMPARISON ===")
    print(f"{'Algorithm':<22} {'Avg Turnaround':<18} {'Avg Waiting':<15}")
    for algo, (tat, wt) in results.items():
        print(f"{algo:<22} {tat:<18.2f} {wt:<15.2f}")

    best_algo = min(results.items(), key=lambda item: item[1][1])
    print(f"\nLowest Average Waiting Time: {best_algo[0]} ({best_algo[1][1]:.2f})")