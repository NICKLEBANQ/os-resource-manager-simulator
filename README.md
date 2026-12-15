# OS Resource Manager Simulator

An interactive Python console application simulating core Operating System resource management subsystems using only standard Python 3.15 built-in libraries (`os`, `csv`, `hashlib`, `datetime`, `collections`, `copy`).

## Author
- **Name:** Nickle S. Banquito
- **Student ID / Personal Dataset Key:** `424004491`

## Features & Modules
1. **Module A – Processor Manager (`module_a_cpu.py`)**: Simulates FCFS, SJN, Priority, and Round Robin CPU scheduling with Gantt charts, Turnaround/Waiting time calculations, CSV import (`data/sample_cpu.csv`), and side-by-side comparison.
2. **Module B – Memory Manager (`module_b_memory.py`)**: Simulates First-Fit, Best-Fit, and Worst-Fit contiguous memory partition allocation/deallocation, plus FIFO, LRU, and Optimal page replacement algorithms.
3. **Module C – Device Manager (`module_c_disk.py`)**: Simulates FCFS, SSTF, and SCAN disk arm scheduling with seek sequence traces and total cylinder movement metrics.
4. **Module D – File Manager & Security (`module_d_files.py`)**: Simulates user authentication with SHA-256 password hashing, role-based access control (`admin` vs. regular users), `rwx` permissions, and timestamped security audit logs.
5. **Module E – Deadlock Manager (`module_e_deadlock.py`)**: Implements Banker's Algorithm for Need matrix calculation, safe-state detection, safe sequence generation, and dynamic resource request validation.

## How to Run
Ensure Python 3.10+ (tested on Python 3.15) is installed, then run:
```bash
python main.py
