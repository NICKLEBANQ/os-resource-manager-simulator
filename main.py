from utils import get_int
from module_a_cpu import run_module_a
from module_b_memory import run_module_b
from module_c_disk import run_module_c
from module_d_files import run_module_d
from module_e_deadlock import run_module_e

def main():
    while True:
        print("\n==========================================")
        print("   OS RESOURCE MANAGER SIMULATOR (PY)     ")
        print("==========================================")
        print("1. Module A - Processor Manager (CPU Scheduling)")
        print("2. Module B - Memory Manager (Allocation & Paging)")
        print("3. Module C - Device Manager (Disk Scheduling)")
        print("4. Module D - File Manager & Security")
        print("5. Module E - Deadlock Manager (Banker's Algorithm)")
        print("0. Exit")
        choice = get_int("Select module: ", 0, 5)

        if choice == 1:
            run_module_a()
        elif choice == 2:
            run_module_b()
        elif choice == 3:
            run_module_c()
        elif choice == 4:
            run_module_d()
        elif choice == 5:
            run_module_e()
        elif choice == 0:
            print("Exiting OS Resource Manager Simulator. Goodbye!")
            break

if __name__ == "__main__":
    main()