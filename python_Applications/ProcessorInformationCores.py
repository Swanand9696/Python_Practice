import psutil

import platform

print("Processor:",platform.processor())
print("Architecture :",platform.machine())
print("Physical cores :",psutil.cpu_count(logical=False))
print("logical cores :",psutil.cpu_count(logical=True))