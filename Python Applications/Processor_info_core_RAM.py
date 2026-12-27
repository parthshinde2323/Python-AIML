import platform
import psutil

print("\nProcessor :",platform.processor())
print("\nArchitecture :",platform.machine())

print("\nPhysical cores:",psutil.cpu_count(logical=False))
print("\nLogical cores:",psutil.cpu_count(logical=True))

RAM = psutil.virtual_memory()
print("\nTotal RAM :",RAM.total / (1024**3),"GB")

HDD = psutil.disk_usage("/")
print("\nTotal disk size :",HDD.total / (1024**3),"GB")
print("\nUsed disk size :",HDD.used / (1024**3),"GB" )
print("\nFree disk size :",HDD.free / (1024**3),"GB")
