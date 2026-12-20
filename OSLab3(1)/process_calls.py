import os

print("Parent Process ID:", os.getpid(), flush=True)

pid = os.fork()

if pid == 0:
    print("Child Process ID:", os.getpid())
    print("Parent of Child:", os.getppid())
    os.execlp("ls", "ls")

else:
    os.waitpid(pid, 0)
    print("Child process completed")