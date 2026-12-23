import subprocess
import sys

packages = sys.argv[2:]

result = subprocess.check_output(
    [sys.executable, "-m", "pip", "freeze"],
    text=True
)

installed = {
    line.split("==")[0].lower(): line
    for line in result.splitlines()
    if "==" in line
}

with open(sys.argv[1], "w") as file:
    for package in packages:
        name = package.lower()
        if name in installed:
            file.write(installed[name] + "\n")
        else:
            print(f"{package} is not installed")