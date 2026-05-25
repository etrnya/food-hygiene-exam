import sys
import pkg_resources

print("Python version:", sys.version)
installed_packages = [d.project_name for d in pkg_resources.working_set]
print("Installed packages:")
for pkg in sorted(installed_packages):
    print(f"  {pkg}")
