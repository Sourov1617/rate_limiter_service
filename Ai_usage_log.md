This error happens because your Python environment doesn't know where to look for your folders as packages. Here is the easiest way to fix it right now:

Step 1: Add __init__.py files
This tells Python, "treat these folders as modules."

Go to your src folder. Create a new, empty file inside it named __init__.py.

Go to your demo folder. Create an empty file inside it named __init__.py.

Go to your tests folder. Create an empty file inside it named __init__.py.

Step 2: Set the PYTHONPATH (The "Magic" Fix)
If adding the files doesn't immediately work, it means your terminal isn't looking at the current folder for modules. You can fix this by adding the current folder to your system's Python path before you run the script.

Run this command in your terminal exactly as shown:

Bash
set PYTHONPATH=%PYTHONPATH%;.
python demo/simulate.py
Note: The . at the end represents "this current directory." This command tells Python: "When you look for imports, include the current folder."

Step 3: Verify the Import
Double-check your demo/simulate.py file. Since you are in the Submission folder and your file is in demo/, the import line in simulate.py must look exactly like this:

Python
# In demo/simulate.py
from src.main import TokenBucketRateLimiter
Why this is happening:
When you run python demo/simulate.py, Python treats demo as the "home" directory. It looks inside demo for a folder called src, but it can't find one because src is actually at the same level as demo. Setting the PYTHONPATH fixes this by making the root Submission folder the "home" for your code.

Try Step 2 (the set PYTHONPATH command). Does the simulation start running after that?