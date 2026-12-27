"""Print a shelf label and the system that the base image supplies."""
import platform

print("BOLT-M8, shelf 4")
print("Python %s.%s" % platform.python_version_tuple()[:2])
print("C library: " + (platform.libc_ver()[0] or "unknown"))
