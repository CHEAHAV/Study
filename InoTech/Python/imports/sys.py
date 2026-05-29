# System Specific Parameters
import sys

# sys.argv - command line arguments
# python script.py arg1 arg2 arg3
print(sys.argv)                    # ['script.py', 'arg1', 'arg2', 'arg3']
print(sys.argv[0])                 # script.py (script name)
print(sys.argv[1:])                # ['arg1', 'arg2', 'arg3']

# Python path
sys.path                           # List of directories Python searches
sys.path.append('/custom/path')    # Add to Python path

# Modules
sys.modules                        # Dictionary of loaded modules
'math' in sys.modules              # Check if module is loaded
sys.builtin_module_names           # Names of built-in modules

# Standard streams
sys.stdin                          # Standard input
sys.stdout                         # Standard output  
sys.stderr                         # Standard error

# Redirect output
original_stdout = sys.stdout
with open('output.txt', 'w') as f:
    sys.stdout = f
    print("This goes to file")
sys.stdout = original_stdout

# Version info
print(sys.version)                 # Python version string
print(sys.version_info)            # (major, minor, micro, releaselevel, serial)
print(sys.platform)                # 'linux', 'win32', 'darwin' (macOS)

# Implementation
print(sys.implementation.name)     # 'cpython', 'pypy', etc.
print(sys.maxsize)                 # Largest integer Python can handle
print(sys.float_info)              # Float precision info

# Exit the program
sys.exit(0)                        # Exit with status 0 (success)
sys.exit(1)                        # Exit with status 1 (error)

# Last exception info (useful in debuggers)
print(sys.exc_info())              # (type, value, traceback)
print(sys.last_type)               # Last exception type

# Recursion limit
print(sys.getrecursionlimit())     # Default is 1000
sys.setrecursionlimit(2000)        # Set new limit

# Trace function (for debugging)
def trace_func(frame, event, arg):
    print(f"Event: {event} in {frame.f_code.co_name}")
    return trace_func

# sys.settrace(trace_func)         # Enable tracing