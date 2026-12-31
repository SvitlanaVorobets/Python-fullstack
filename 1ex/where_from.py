import json, pathlib, sys
import requests
print(json.__file__)        # stdlib location
print(requests.__file__)    # site-packages
print(sorted(sys.stdlib_module_names)[:20])   # Python 3.10+
