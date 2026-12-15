import copy
from utils import get_int, get_int_list, get_nonempty_str

def allocate_partitions(blocks, jobs, strategy):
    # Each block tracks capacity, remaining free space, and list of assigned jobs
    mem = [{"id": f"B{i+1}", "size": b, "free": b, "jobs": []} for i, b in enumerate(blocks)]
    waiting = []

    for j_idx, j_size in enumerate(jobs):
        job_name = f"J{j_idx+1}({j_size}KB)"
        candidates = [b for b in mem if b["free"] >= j_size]
        if not candidates:
            waiting.append((f"J{j_idx+1}", j_size))
            continue

        if strategy == "First-Fit":
            chosen = candidates[0]
        elif strategy == "Best-Fit":
            chosen = min(candidates, key=lambda b: b["free"] - j_size)
        elif strategy == "Worst-Fit":
            chosen = max(candidates, key=lambda b: b["free"] - j_size)

        chosen["jobs"].append((f"J{j_idx+1}", j_size))
        chosen["free"] -= j_size

    return mem, waiting

def print_memory_map(title, mem, waiting):
    print(f"\n--- {title} ---")
    for b in mem:
        assigned = ", ".join(f"{jid}({sz})" for jid, sz in b["jobs"]) if b["jobs"] else "EMPTY"
        print(f"{b['id']} [Total: {b['size']} KB] -> Jobs: {assigned} | Internal Frag / Free: {b['free']} KB")
    if waiting:
        print("Waiting Jobs:", ", ".join(f"{jid}({sz} KB)" for jid, sz in waiting))
    else:
        print("Waiting Jobs: None")

def partition_menu():
    blocks = get_int_list("Enter memory block sizes (KB, space-separated): ", 1)
    jobs = get_int_list("Enter job sizes in order (KB, space-separated): ", 1)

    states = {}
    for strat in ["First-Fit", "Best-Fit", "Worst-Fit"]:
        mem, waiting = allocate_partitions(blocks, jobs, strat)
        states[strat] = (mem, waiting)
        print_memory_map(strat, mem, waiting)

    # Interactive Deallocation Demo
    print("\nTest Deallocation? (1 = Yes, 0 = No)")
    if get_int("Choice: ", 0, 1) == 1:
        print("Select strategy map to modify: 1. First-Fit  2. Best-Fit  3. Worst-Fit")
        s_map = {1: "First-Fit", 2: "Best-Fit", 3: "Worst-Fit"}[get_int("Choice: ", 1, 3)]
        mem, waiting = states[s_map]
        target = get_nonempty_str("Enter Job ID to free (e.g., J1): ").upper()
        freed = False
        for b in mem:
            for item in list(b["jobs"]):
                if item[0] == target:
                    b["jobs"].remove(item)
                    b["free"] += item[1]
                    freed = True
        if freed:
            print_memory_map(f"{s_map} (After freeing {target})", mem, waiting)
        else:
            print(f"Job {target} was not allocated in {s_map}.")

def page_replacement_menu():
    ref = get_int_list("Enter page reference string (space-separated): ", 0)
    frames_count = get_int("Enter number of frames: ", 1)

    for algo in ["FIFO", "LRU", "Optimal"]:
        frames = []
        fifo_queue = []
        recent = {}
        faults = 0
        print(f"\n=== {algo} Page Replacement ===")

        for step, page in enumerate(ref):
            status = "HIT"
            if page not in frames:
                status = "FAULT"
                faults += 1
                if len(frames) < frames_count:
                    frames.append(page)
                    fifo_queue.append(page)
                else:
                    if algo == "FIFO":
                        victim = fifo_queue.pop(0)
                        fifo_queue.append(page)
                    elif algo == "LRU":
                        victim = min(frames, key=lambda p: recent[p])
                    elif algo == "Optimal":
                        future = ref[step + 1:]
                        victim = max(frames, key=lambda p: future.index(p) if p in future else float("inf"))
                    frames[frames.index(victim)] = page
            recent[page] = step
            print(f"Step {step+1:02d} | Ref: {page} | Frames: {str(frames):<18} | {status}")
        print(f"Total Page Faults ({algo}): {faults}")

def run_module_b():
    print("\n--- MODULE B: MEMORY MANAGER ---")
    print("1. Partition Allocation & Deallocation")
    print("2. Page Replacement (FIFO, LRU, Optimal)")
    choice = get_int("Select sub-module: ", 1, 2)
    if choice == 1:
        partition_menu()
    else:
        page_replacement_menu()