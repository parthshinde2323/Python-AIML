import platform
import psutil

print("\nProcessor :",platform.processor())
print("\nArchitecture :",platform.machine())

print("\nPhysical cores:",psutil.cpu_count(logical=False))
print("\nLogical cores:",psutil.cpu_count(logical=True))
