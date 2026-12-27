"""Print the settings that the container received."""
import os

print("version:", os.environ.get("APP_VERSION", "unknown"))
print("mode:", os.environ.get("APP_MODE", "unknown"))
