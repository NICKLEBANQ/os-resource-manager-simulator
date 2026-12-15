import hashlib
from datetime import datetime
from utils import get_int, get_nonempty_str

def hash_pw(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

# Pre-seeded users with hashed passwords (never plaintext)
USERS = {
    "admin": {"password_hash": hash_pw("admin123"), "role": "admin"},
    "alice": {"password_hash": hash_pw("alice123"), "role": "user"},
    "bob":   {"password_hash": hash_pw("bob123"),   "role": "user"},
}

# Simulated filesystem: filename -> content, owner, permissions per user
FILESYSTEM = {
    "system.conf": {
        "content": "KERNEL_MODE=1",
        "owner": "admin",
        "perms": {"admin": "rwx", "alice": "r--", "bob": "---"}
    },
    "notes.txt": {
        "content": "OS Capstone Draft",
        "owner": "alice",
        "perms": {"admin": "rwx", "alice": "rwx", "bob": "rw-"}
    }
}

ACCESS_LOG = []

def log_event(user, action, filename, allowed):
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    status = "ALLOWED" if allowed else "DENIED"
    ACCESS_LOG.append(f"[{ts}] User: {user:<8} | Action: {action:<10} | File: {filename:<15} | {status}")

def check_perm(user, filename, needed_char):
    if USERS[user]["role"] == "admin":
        return True
    perms = FILESYSTEM[filename]["perms"].get(user, "---")
    return needed_char in perms

def run_module_d():
    print("\n--- MODULE D: FILE MANAGER & SECURITY ---")
    print("Default accounts -> admin:admin123 | alice:alice123 | bob:bob123")
    username = get_nonempty_str("Username: ")
    password = get_nonempty_str("Password: ")

    if username not in USERS or USERS[username]["password_hash"] != hash_pw(password):
        log_event(username, "LOGIN", "SYSTEM", False)
        print("Authentication failed! Invalid username or password.")
        return

    role = USERS[username]["role"]
    log_event(username, "LOGIN", "SYSTEM", True)
    print(f"Welcome, {username} (Role: {role.upper()})")

    while True:
        print("\n1. List Files  2. Create File  3. Read File  4. Rename File")
        print("5. Delete File 6. Change Permissions (Admin)  7. View Access Log  8. Logout")
        choice = get_int("Select action: ", 1, 8)

        if choice == 1:
            for fname, meta in FILESYSTEM.items():
                p = meta["perms"].get(username, "---")
                print(f"- {fname:<15} | Owner: {meta['owner']:<8} | Your Perms: {p}")

        elif choice == 2:
            fname = get_nonempty_str("New filename: ")
            if fname in FILESYSTEM:
                print("Error: File already exists.")
                continue
            content = get_nonempty_str("File content: ")
            FILESYSTEM[fname] = {
                "content": content,
                "owner": username,
                "perms": {u: ("rwx" if u in (username, "admin") else "r--") for u in USERS}
            }
            log_event(username, "CREATE", fname, True)
            print(f"File '{fname}' created.")

        elif choice == 3:
            fname = get_nonempty_str("Filename to read: ")
            if fname not in FILESYSTEM:
                print("Error: File does not exist.")
                continue
            if check_perm(username, fname, "r"):
                log_event(username, "READ", fname, True)
                print(f"Content of '{fname}': {FILESYSTEM[fname]['content']}")
            else:
                log_event(username, "READ", fname, False)
                print("ACCESS DENIED: Read permission required.")

        elif choice == 4:
            old_name = get_nonempty_str("Current filename: ")
            if old_name not in FILESYSTEM:
                print("Error: File does not exist.")
                continue
            if check_perm(username, old_name, "w"):
                new_name = get_nonempty_str("New filename: ")
                FILESYSTEM[new_name] = FILESYSTEM.pop(old_name)
                log_event(username, "RENAME", f"{old_name}->{new_name}", True)
                print("File renamed.")
            else:
                log_event(username, "RENAME", old_name, False)
                print("ACCESS DENIED: Write permission required.")

        elif choice == 5:
            fname = get_nonempty_str("Filename to delete: ")
            if fname not in FILESYSTEM:
                print("Error: File does not exist.")
                continue
            if check_perm(username, fname, "w"):
                del FILESYSTEM[fname]
                log_event(username, "DELETE", fname, True)
                print("File deleted.")
            else:
                log_event(username, "DELETE", fname, False)
                print("ACCESS DENIED: Write permission required.")

        elif choice == 6:
            if role != "admin":
                log_event(username, "CHMOD", "SYSTEM", False)
                print("ACCESS DENIED: Only admins can modify permissions.")
                continue
            fname = get_nonempty_str("Filename: ")
            if fname not in FILESYSTEM:
                print("Error: File does not exist.")
                continue
            target_user = get_nonempty_str("Target username: ")
            if target_user not in USERS:
                print("Error: User does not exist.")
                continue
            new_perm = get_nonempty_str("New permissions (e.g., rwx, rw-, r--, ---): ")
            FILESYSTEM[fname]["perms"][target_user] = new_perm
            log_event(username, "CHMOD", f"{fname}:{target_user}={new_perm}", True)
            print("Permissions updated.")

        elif choice == 7:
            print("\n=== SECURITY ACCESS LOG ===")
            for entry in ACCESS_LOG:
                print(entry)

        elif choice == 8:
            log_event(username, "LOGOUT", "SYSTEM", True)
            break