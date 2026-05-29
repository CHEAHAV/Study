import os
# Directory operations
os.getcwd()                     # Get current working directory
os.chdir('/path/to/dir')        # Change directory
os.listdir('.')                 # List directory contents
os.mkdir('new_dir')             # Create directory
os.makedirs('dir/subdir', exist_ok=True)  # Create nested directories
os.rmdir('empty_dir')           # Remove empty directory
os.removedirs('dir/subdir')     # Remove nested directories

# File paths
path = "/home/user/file.txt"
print(os.path.basename(path))      # file.txt
print(os.path.dirname(path))       # /home/user
print(os.path.split(path))         # ('/home/user', 'file.txt')
print(os.path.splitext(path))      # ('/home/user/file', '.txt')
print(os.path.join('dir', 'sub', 'file.txt'))  # dir/sub/file.txt

# File existence and properties
os.path.exists('file.txt')         # Check if exists
os.path.isfile('file.txt')         # Check if is file
os.path.isdir('dir')               # Check if is directory
os.path.getsize('file.txt')        # File size in bytes
os.path.getmtime('file.txt')       # Last modification time

# Environment variables
os.environ['HOME']                 # Get environment variable
os.environ.get('VAR', 'default')   # Get with default
os.environ['NEW_VAR'] = 'value'    # Set environment variable (current process)

# System information
os.name                            # 'posix', 'nt', 'java'
os.cpu_count()                     # Number of CPUs
os.uname()                         # System info (POSIX)

os.system('ls -la')                # Execute shell command
os.startfile('document.pdf')       # Open file with default app (Windows)
os.getpid()                        # Current process ID
os.getppid()                       # Parent process ID

# Walking directory tree
for root, dirs, files in os.walk('.'):
    print(f"Root: {root}")
    print(f"Directories: {dirs}")
    print(f"Files: {files}")