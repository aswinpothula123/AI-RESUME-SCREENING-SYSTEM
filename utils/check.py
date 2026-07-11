import os
from utils import similarity

print("=" * 60)
print("🔍 SYSTEM DIAGNOSTIC PATH CHECK")
print("=" * 60)
# This will show EXACTLY where Python is loading your file from
print(f"📍 File path being loaded: {os.path.abspath(similarity.__file__)}")

# This prints out the actual function arguments Python sees
import inspect
args = inspect.signature(similarity.calculate_similarity)
print(f"⚙️ Arguments expected by function: {args}")
print("=" * 60)