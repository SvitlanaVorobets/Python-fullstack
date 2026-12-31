Ex 1: Know your interpreter
python3 --version
Python 3.15.3

which -a python
/c/Users/Svitlana/AppData/Local/Microsoft/WindowsApps/python
/c/Users/Svitlana/AppData/Local/Python/bin/python

python3 -c "import sys; print(sys.executable); print(sys.version); print(sys.path)"
C:\Users\Svitlana\AppData\Local\Python\pythoncore-3.15-64\python.exe
3.15.3 (tags/v3.15.3:3c3c05e, Dec  8 2026, 12:38:11) [MSC v.1952 64 bit (AMD64)]
['', 'C:\\Users\\Svitlana\\AppData\\Local\\Python\\pythoncore-3.15-64\\python315.zip', 'C:\\Users\\Svitlana\\AppData\\Local\\Python\\pythoncore-3.15-64\\DLLs', 'C:\\Users\\Svitlana\\AppData\\Local\\Python\\pythoncore-3.15-64\\Lib', 'C:\\Users\\Svitlana\\AppData\\Local\\Python\\pythoncore-3.15-64', 'C:\\Users\\Svitlana\\AppData\\Local\\Python\\pythoncore-3.15-64\\Lib\\site-packages']

1) I found two Python-related executables in my PATH:
- WindowsApps Python alias.
- Python executable located in the Local/Python/bin directory.
However, these do not necessarily represent two separate Python installations. By checking sys.executable, I confirmed that my active interpreter is Python 3.15.3, located in the pythoncore-3.15-64 directory.

2) sys.executable returns the path to the Python interpreter currently running the code.

sys.path contains directories Python searches when importing modules, including the standard library and third-party packages.

Ex 2: Run a file and see __name__
python3 hello.py
Hello, __name__ = __main__

python3 -c "import hello"
Hello, __name__ = hello

When Python executes a file directly, it assigns the special variable __name__ the value "__main__".
But when Python imports a file, __name__ gets the module's name, which in this case is "hello".

After adding if __name__ == "__main__":
python3 hello.py
Hello, __name__ = __main__
Another approach

python3 -c "import hello"
Hello, __name__ = hello

So the if __name__ == "__main__": condition allows to separate reusable code from code that should execute only when the file is run directly.

Ex 3: See how source code is executed
python3 -c "import hello"
Hello, __name__ = hello

ls __pycache__
hello.cpython-315.pyc

python3 -m dis hello.py
  0           RESUME                   0

  1           LOAD_NAME                0 (print)
              PUSH_NULL
              LOAD_CONST               0 ('Hello, __name__ =')
              LOAD_NAME                1 (__name__)
              CALL                     2
              POP_TOP

  3           LOAD_NAME                1 (__name__)
              LOAD_CONST               1 ('__main__')
              COMPARE_OP              88 (bool(==))
              POP_JUMP_IF_FALSE       11 (to L1)
              NOT_TAKEN

  4           LOAD_NAME                0 (print)
              PUSH_NULL
              LOAD_CONST               2 ('Another approach')
              CALL                     1
              POP_TOP
              LOAD_COMMON_CONSTANT     7 (None)
              RETURN_VALUE

  3   L1:     LOAD_COMMON_CONSTANT     7 (None)
              RETURN_VALUE

Python follows a three-stage execution process:

Source code: Python code written in .py files.

Bytecode: Python compiles source code into intermediate bytecode instructions, which can be cached in .pyc files inside __pycache__.

Python Virtual Machine: The PVM executes the bytecode instructions.

Current timestamp: ls -l --full-time __pycache__
total 1
-rw-r--r-- 1 Svitlana 197121 285 2026-12-14 19:35:28.226631800 +0200 hello.cpython-315.pyc

Edited timestamp: ls -l --full-time __pycache__
total 1
-rw-r--r-- 1 Svitlana 197121 285 2026-12-14 19:48:48.162004200 +0200 hello.cpython-315.pyc

Ex 4: REPL drill

python3
Python 3.15.3 (tags/v3.15.3:3c3c05e, Dec  8 2026, 12:38:11) [MSC v.1952 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL (https://aka.ms/python-native-repl)
>>> 2 ** 100
1267650600228229401496703205376
>>> _ * 2
2535301200456458802993406410752
>>> import os; dir(os)
['DirEntry', 'EX_OK', 'F_OK', 'GenericAlias', 'Mapping', 'MutableMapping', 'O_APPEND', 'O_BINARY', 'O_CREAT', 'O_EXCL', 'O_NOINHERIT', 'O_RANDOM', 'O_RDONLY', 'O_RDWR', 'O_SEQUENTIAL', 'O_SHORT_LIVED', 'O_TEMPORARY', 'O_TEXT', 'O_TRUNC', 'O_WRONLY', 'P_DETACH', 'P_NOWAIT', 'P_NOWAITO', 'P_OVERLAY', 'P_WAIT', 'PathLike', 'R_OK', 'SEEK_CUR', 'SEEK_END', 'SEEK_SET', 'TMP_MAX', 'W_OK', 'X_OK', '_AddedDllDirectory', '_Environ', '__all__', '__builtins__', '__doc__', '__file__', '__loader__', '__name__', '__package__', '__spec__', '_check_methods', '_create_environ', '_execvpe', '_exists', '_exit', '_fspath', '_get_exports_list', '_walk_symlinks_as_files', '_wrap_close', 'abc', 'abort', 'access', 'add_dll_directory', 'altsep', 'chdir', 'chmod', 'close', 'closerange', 'cpu_count', 'curdir', 'defpath', 'device_encoding', 'devnull', 'dup', 'dup2', 'environ', 'error', 'execl', 'execle', 'execlp', 'execlpe', 'execv', 'execve', 'execvp', 'execvpe', 'extsep', 'fchmod', 'fdopen', 'fsdecode', 'fsencode', 'fspath', 'fstat', 'fsync', 'ftruncate', 'get_blocking', 'get_exec_path', 'get_handle_inheritable', 'get_inheritable', 'get_terminal_size', 'getcwd', 'getcwdb', 'getenv', 'getlogin', 'getpid', 'getppid', 'isatty', 'kill', 'lchmod', 'linesep', 'link', 'listdir', 'listdrives', 'listmounts', 'listvolumes', 'lseek', 'lstat', 'makedirs', 'mkdir', 'name', 'open', 'pardir', 'path', 'pathsep', 'pipe', 'popen', 'process_cpu_count', 'putenv', 'read', 'readinto', 'readlink', 'reload_environ', 'remove', 'removedirs', 'rename', 'renames', 'replace', 'rmdir', 'scandir', 'sep', 'set_blocking', 'set_handle_inheritable', 'set_inheritable', 'spawnl', 'spawnle', 'spawnv', 'spawnve', 'st', 'startfile', 'stat', 'stat_result', 'statvfs_result', 'strerror', 'supports_bytes_environ', 'supports_dir_fd', 'supports_effective_ids', 'supports_fd', 'supports_follow_symlinks', 'symlink', 'sys', 'system', 'terminal_size', 'times', 'times_result', 'truncate', 'umask', 'uname_result', 'unlink', 'unsetenv', 'urandom', 'utime', 'waitpid', 'waitstatus_to_exitcode', 'walk', 'write']
>>> help(os.path.join)
Help on function join in module ntpath:                                                                                             

join(path, /, *paths)
    # Join two (or more) paths.

>>> import this
The Zen of Python, by Tim Peters

Beautiful is better than ugly.
Explicit is better than implicit.
Simple is better than complex.
Complex is better than complicated.
Flat is better than nested.
Sparse is better than dense.
Readability counts.
Special cases aren't special enough to break the rules.
Although practicality beats purity.
Errors should never pass silently.
Unless explicitly silenced.
In the face of ambiguity, refuse the temptation to guess.
There should be one-- and preferably only one --obvious way to do it.
Although that way may not be obvious at first unless you're Dutch.
Now is better than never.
Although never is often better than *right* now.
If the implementation is hard to explain, it's a bad idea.
If the implementation is easy to explain, it may be a good idea.
Namespaces are one honking great idea -- let's do more of those!
>>> exit()

Ex 5: Create, inspect, activate, deactivate
python3 -m venv .venv

ls .venv .venv/bin
ls: cannot access '.venv/bin': No such file or directory
.venv:
Include/  Lib/  pyvenv.cfg  Scripts/

ls .venv .venv
.venv:
Include/  Lib/  pyvenv.cfg  Scripts/

.venv:
Include/  Lib/  pyvenv.cfg  Scripts/

cat .venv/pyvenv.cfg
home = C:\Users\Svitlana\AppData\Local\Python\pythoncore-3.15-64
include-system-site-packages = false
version = 3.15.3
executable = C:\Users\Svitlana\AppData\Local\Python\pythoncore-3.15-64\python.exe
command = C:\Users\Svitlana\AppData\Local\Python\pythoncore-3.15-64\python.exe -m venv C:\Users\Svitlana\Desktop\back\.venv

source .venv/Scripts/activate
(.venv) 

which python && python -c "import sys; print(sys.prefix, sys.base_prefix)"
/c/Users/Svitlana/Desktop/back/.venv/Scripts/python
C:\Users\Svitlana\Desktop\back\.venv C:\Users\Svitlana\AppData\Local\Python\pythoncore-3.15-64
(.venv) 

pip --version
pip 26.3 from C:\Users\Svitlana\Desktop\back\.venv\Lib\site-packages\pip (python 3.15)
(.venv) 

deactivate

which python
/c/Users/Svitlana/AppData/Local/Microsoft/WindowsApps/python

Inside the venv:
- sys.prefix — path to virtual environment.
- sys.base_prefix — path to original Python installation.
Outside the venv, both point to the base Python installation.

Activation modifies shell's PATH environment variable.
- Before: Windows searches for Python in its usual PATH directories.
- After: .venv/Scripts is placed at the beginning of PATH, so the virtual environment's Python is found first.

Ex 6: Prove isolation
python3 -m venv env_a && python3 -m venv env_b

source env_a/Scripts/activate && pip install requests && deactivate
Collecting requests
  Downloading requests-2.34.2-py3-none-any.whl.metadata (4.8 kB)
Collecting charset_normalizer<4,>=2 (from requests)
  Downloading charset_normalizer-3.5.3-cp315-cp315-win_amd64.whl.metadata (44 kB)
Collecting idna<4,>=2.5 (from requests)
...

source env_b/Scripts/activate && python -c "import requests" 
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import requests
ModuleNotFoundError: No module named 'requests'
(env_b) 

deactivate
env_a/Scripts/python -c "import requests; print(requests.__file__)"
C:\Users\Svitlana\Desktop\back\env_a\Lib\site-packages\requests\__init__.py

Ex 7: Why isolation matters (conflict simulation)
python3 -m venv proj_old && python3 -m venv proj_new

proj_old/Scripts/pip install "requests==2.25.1"
Collecting requests==2.25.1
  Downloading requests-2.25.1-py2.py3-none-any.whl.metadata (4.2 kB)
Collecting chardet<5,>=3.0.2 (from requests==2.25.1)
  Downloading chardet-4.0.0-py2.py3-none-any.whl.metadata (3.5 kB)
...

proj_new/Scripts/pip install "requests==2.32.3"
Collecting requests==2.32.3
  Downloading requests-2.32.3-py3-none-any.whl.metadata (4.6 kB)
Collecting charset-normalizer<4,>=2 (from requests==2.32.3)
  Using cached charset_normalizer-3.5.3-cp315-cp315-win_amd64.whl.metadata (44 kB)
Collecting idna<4,>=2.5 (from requests==2.32.3)
...

proj_old/Scripts/python -c "import requests; print(requests.__version__)"
2.25.1

proj_new/Scripts/python -c "import requests; print(requests.__version__)"
2.32.3

Ex 8: Venvs are disposable
rm -rf env_a env_b proj_old proj_new
echo ".venv/" > .gitignore

A virtual environment should never be committed to Git or copied between machines because:
1. Absolute paths: Activation scripts contain machine-specific paths to the Python interpreter.
2. OS differences: Windows and Linux use different directory structures and executables.
3. Portability: Dependencies and compiled packages may differ between operating systems.
4. Repository size: Venvs contain many unnecessary files.

Ex 9: Install, inspect, list
source .venv/Scripts/activate

pip install requests
Collecting requests
  Using cached requests-2.34.2-py3-none-any.whl.metadata (4.8 kB)
Collecting charset_normalizer<4,>=2 (from requests)
  Using cached charset_normalizer-3.5.3-cp315-cp315-win_amd64.whl.metadata (44 kB)
Collecting idna<4,>=2.5 (from requests)
...

python -m pip show requests
Name: requests
Version: 2.34.2
Summary: Python HTTP for Humans.
Home-page: 
Author: 
Author-email: Kenneth Reitz <me@kennethreitz.org>
License: Apache-2.0
Location: C:\Users\Svitlana\Desktop\back\.venv\Lib\site-packages
Requires: certifi, charset_normalizer, idna, urllib3
Required-by: 
(.venv) 

pip list
Package            Version
------------------ ----------
certifi            2026.11.20
charset-normalizer 3.5.3
idna               3.22
pip                26.3
requests           2.34.2
urllib3            2.8.0
(.venv) 

pip show requests
Name: requests
Version: 2.34.2
Summary: Python HTTP for Humans.
Home-page: 
Author: 
Author-email: Kenneth Reitz <me@kennethreitz.org>
License: Apache-2.0
Location: C:\Users\Svitlana\Desktop\back\.venv\Lib\site-packages
Requires: certifi, charset_normalizer, idna, urllib3
Required-by: 
(.venv) 

pip freeze
certifi==2026.11.20
charset-normalizer==3.5.3
idna==3.22
requests==2.34.2
urllib3==2.8.0
(.venv) 

pip list shows 6 packages.

The dependency tree:

requests
   --certifi
   --charset-normalizer
   --idna
   --urllib3

pip show certifi
pip show charset-normalizer
pip show idna
pip show urllib3

pip install pipdeptree && pipdeptree
Collecting pipdeptree
  Downloading pipdeptree-4.2.22-cp311-abi3-win_amd64.whl.metadata (4.6 kB)
Collecting nab>=0.0.33 (from pipdeptree)
  Downloading nab-0.0.34-py3-none-any.whl.metadata (6.4 kB)
Collecting nab-index>=0.0.19 (from pipdeptree)
...

requests==2.34.2
┣━━ ✓ certifi required: >=2023.5.7 installed: 2026.11.20
┣━━ ✓ charset-normalizer required: >=2,<4 installed: 3.5.3
┣━━ ✓ idna required: >=2.5,<4 installed: 3.22
┗━━ ✓ urllib3 required: >=1.26,<3 installed: 2.8.0

Ex 10: Versions and upgrades

pip index versions requests 
requests (2.34.2)
Available versions: 2.34.2, 2.34.1, 2.34.0, 2.33.1, 2.33.0, 2.32.5, 2.32.4, 2.32.3, 2.32.2, 2.31.0, 2.30.0, 2.29.0, 2.28.2, 2.28.1, 2.28.0, 2.27.1, 2.27.0, 2.26.0, 2.25.1, 2.25.0, 2.24.0, 2.23.0, 2.22.0, 2.21.0, 2.20.1, 2.20.0, 2.19.1, 2.19.0, 2.18.4, 2.18.3, 2.18.2, 2.18.1, 2.18.0, 2.17.3, 2.17.2, 2.17.1, 2.17.0, 2.16.5, 2.16.4, 2.16.3, 2.16.2, 2.16.1, 2.16.0, 2.15.1, 2.14.2, 2.14.1, 2.14.0, 2.13.0, 2.12.5, 2.12.4, 2.12.3, 2.12.2, 2.12.1, 2.12.0, 2.11.1, 2.11.0, 2.10.0, 2.9.2, 2.9.1, 2.9.0, 2.8.1, 2.8.0, 2.7.0, 2.6.2, 2.6.1, 2.6.0, 2.5.3, 2.5.2, 2.5.1, 2.5.0, 2.4.3, 2.4.2, 2.4.1, 2.4.0, 2.3.0, 2.2.1, 2.2.0, 2.1.0, 2.0.1, 2.0.0, 1.2.3, 1.2.2, 1.2.1, 1.2.0, 1.1.0, 1.0.4, 1.0.3, 1.0.2, 1.0.1, 1.0.0, 0.14.2, 0.14.1, 0.14.0, 0.13.9, 0.13.8, 0.13.7, 0.13.6, 0.13.5, 0.13.4, 0.13.3, 0.13.2, 0.13.1, 0.13.0, 0.12.1, 0.12.0, 0.11.2, 0.11.1, 0.10.8, 0.10.7, 0.10.6, 0.10.4, 0.10.3, 0.10.2, 0.10.1, 0.10.0, 0.9.3, 0.9.2, 0.9.1, 0.9.0, 0.8.9, 0.8.8, 0.8.7, 0.8.6, 0.8.5, 0.8.4, 0.8.3, 0.8.2, 0.8.1, 0.8.0, 0.7.6, 0.7.5, 0.7.4, 0.7.3, 0.7.2, 0.7.1, 0.7.0, 0.6.6, 0.6.5, 0.6.4, 0.6.3, 0.6.2, 0.6.1, 0.6.0, 0.5.1, 0.5.0, 0.4.1, 0.4.0, 0.3.4, 0.3.3, 0.3.2, 0.3.1, 0.3.0, 0.2.4, 0.2.3, 0.2.2, 0.2.1, 0.2.0
  INSTALLED: 2.34.2
  LATEST:    2.34.2

  pip install "requests==2.31.0"
Collecting requests==2.31.0
  Downloading requests-2.31.0-py3-none-any.whl.metadata (4.6 kB)
Requirement already satisfied: charset-normalizer<4,>=2 in .\.venv\Lib\site-packages (from requests==2.31.0) (3.5.3)
Requirement already satisfied: idna<4,>=2.5 in .\.venv\Lib\site-packages (from requests==2.31.0) (3.22)
Requirement already satisfied: urllib3<3,>=1.21.1 in .\.venv\Lib\site-packages (from requests==2.31.0) (2.8.0)
Requirement already satisfied: certifi>=2017.4.17 in .\.venv\Lib\site-packages (from requests==2.31.0) (2026.11.20)
Downloading requests-2.31.0-py3-none-any.whl (62 kB)
Installing collected packages: requests
  Attempting uninstall: requests
    Found existing installation: requests 2.34.2
    Uninstalling requests-2.34.2:
      Successfully uninstalled requests-2.34.2
Successfully installed requests-2.31.0

pip install "requests>=2.30,<3"
Requirement already satisfied: requests<3,>=2.30 in .\.venv\Lib\site-packages (2.31.0)
Requirement already satisfied: charset-normalizer<4,>=2 in .\.venv\Lib\site-packages (from requests<3,>=2.30) (3.5.3)
Requirement already satisfied: idna<4,>=2.5 in .\.venv\Lib\site-packages (from requests<3,>=2.30) (3.22)
Requirement already satisfied: urllib3<3,>=1.21.1 in .\.venv\Lib\site-packages (from requests<3,>=2.30) (2.8.0)
Requirement already satisfied: certifi>=2017.4.17 in .\.venv\Lib\site-packages (from requests<3,>=2.30) (2026.11.20)

pip install "requests~=2.31.0"
Requirement already satisfied: requests~=2.31.0 in .\.venv\Lib\site-packages (2.31.0)
Requirement already satisfied: charset-normalizer<4,>=2 in .\.venv\Lib\site-packages (from requests~=2.31.0) (3.5.3)
Requirement already satisfied: idna<4,>=2.5 in .\.venv\Lib\site-packages (from requests~=2.31.0) (3.22)
Requirement already satisfied: urllib3<3,>=1.21.1 in .\.venv\Lib\site-packages (from requests~=2.31.0) (2.8.0)
Requirement already satisfied: certifi>=2017.4.17 in .\.venv\Lib\site-packages (from requests~=2.31.0) (2026.11.20)

pip install --upgrade requests
Requirement already satisfied: requests in .\.venv\Lib\site-packages (2.31.0)
Collecting requests
  Using cached requests-2.34.2-py3-none-any.whl.metadata (4.8 kB)
Requirement already satisfied: charset_normalizer<4,>=2 in .\.venv\Lib\site-packages (from requests) (3.5.3)
Requirement already satisfied: idna<4,>=2.5 in .\.venv\Lib\site-packages (from requests) (3.22)
Requirement already satisfied: urllib3<3,>=1.26 in .\.venv\Lib\site-packages (from requests) (2.8.0)
Requirement already satisfied: certifi>=2023.5.7 in .\.venv\Lib\site-packages (from requests) (2026.11.20)
Using cached requests-2.34.2-py3-none-any.whl (73 kB)
Installing collected packages: requests
  Attempting uninstall: requests
    Found existing installation: requests 2.31.0
    Uninstalling requests-2.31.0:
      Successfully uninstalled requests-2.31.0
Successfully installed requests-2.34.2

pip list --outdated
Package Version Latest Type
------- ------- ------ -----
pip     26.3    26.3.1 wheel

Ex 11: Uninstall and orphaned dependencies
pip uninstall requests -y
Found existing installation: requests 2.34.2
Uninstalling requests-2.34.2:
  Successfully uninstalled requests-2.34.2
(.venv) 

pip list
Package            Version
------------------ ----------
certifi            2026.11.20
charset-normalizer 3.5.3
idna               3.22
installer          1.1.0
nab                0.0.34
nab-candidates     0.0.34
nab-index          0.0.34
nab-markersets     0.0.34
nab-project        0.0.34
nab-provider       0.0.34
nab-resolver       0.0.34
packaging          26.4
pip                26.3
pipdeptree         4.2.22
pyproject_hooks    1.3.3
tomli              2.5.0
truststore         0.10.5
urllib3            2.8.0
(.venv) 

pip list --not-required
Package            Version
------------------ ----------
certifi            2026.11.20
charset-normalizer 3.5.3
idna               3.22
pip                26.3
pipdeptree         4.2.22
truststore         0.10.5
urllib3            2.8.0
(.venv) 

Packages left behind: certifi, charset-normalizer, idna, urllib3.

Why? pip uninstall requests removes only requests, not its dependencies. Pip doesn't automatically remove them because other installed packages might also depend on them.

How to clean up? The easiest and safest way is to recreate the virtual environment:

Ex 12: Requirements files and pinning

pip install requests rich
Collecting requests
  Using cached requests-2.34.2-py3-none-any.whl.metadata (4.8 kB)
Collecting rich
  Downloading rich-15.0.0-py3-none-any.whl.metadata (18 kB)
...

pip freeze > requirements.txt
(.venv) 

cat requirements.txt
certifi==2026.11.20
charset-normalizer==3.5.3
idna==3.22
installer==1.1.0
markdown-it-py==4.3.0
mdurl==0.1.2
nab==0.0.34
nab-candidates==0.0.34
nab-index==0.0.34
nab-markersets==0.0.34
nab-project==0.0.34
nab-provider==0.0.34
nab-resolver==0.0.34
packaging==26.4
pipdeptree==4.2.22
Pygments==2.21.0
pyproject_hooks==1.3.3
requests==2.34.2
rich==15.0.0
tomli==2.5.0
truststore==0.10.5
urllib3==2.8.0
(.venv) 

deactivate && rm -rf .venv

python3 -m venv .venv && source .venv/Scripts/activate
(.venv) 

pip install -r requirements.txt
Collecting certifi==2026.11.20 (from -r requirements.txt (line 1))
  Using cached certifi-2026.11.20-py3-none-any.whl.metadata (2.5 kB)
Collecting charset-normalizer==3.5.3 (from -r requirements.txt (line 2))
  Using cached charset_normalizer-3.5.3-cp315-cp315-win_amd64.whl.metadata (44 kB)
...

pip list
Package            Version
------------------ ----------
certifi            2026.11.20
charset-normalizer 3.5.3
idna               3.22
installer          1.1.0
markdown-it-py     4.3.0
mdurl              0.1.2
nab                0.0.34
nab-candidates     0.0.34
nab-index          0.0.34
nab-markersets     0.0.34
nab-project        0.0.34
nab-provider       0.0.34
nab-resolver       0.0.34
packaging          26.4
pip                26.3
pipdeptree         4.2.22
Pygments           2.21.0
pyproject_hooks    1.3.3
requests           2.34.2
rich               15.0.0
tomli              2.5.0
truststore         0.10.5
urllib3            2.8.0
(.venv) 

Fully pinned requirements.txt:
- Good for deployment because it installs exact versions, making environments reproducible.
- Bad as the only record of intent because it includes transitive dependencies, not just packages you explicitly chose.
requirements.in:
Contains direct dependencies (requests, rich) and documents what your project actually needs.

Lock file vs requests>=2:
- requests>=2 allows different versions and potentially different dependency combinations.
- A lock file records exact versions of all dependencies, ensuring consistent installations across machines.
Takeaway: requirements.in describes your dependencies; requirements.txt locks their exact versions for reproducibility.

Ex 13: Standard library versus third-party
import json, pathlib, sys
import requests
print(json.__file__)        # stdlib location
print(requests.__file__)    # site-packages
print(sorted(sys.stdlib_module_names)[:20])   # Python 3.10+

C:\Users\Svitlana\AppData\Local\Python\pythoncore-3.15-64\Lib\json\__init__.py
C:\Users\Svitlana\Desktop\back\.venv\Lib\site-packages\requests\__init__.py
['__future__', '_abc', '_aix_support', '_android_support', '_apple_support', '_ast', '_ast_unparse', '_asyncio', '_bisect', '_blake2', '_bz2', '_codecs', '_codecs_cn', '_codecs_hk', '_codecs_iso2022', '_codecs_jp', '_codecs_kr', '_codecs_tw', '_collections', '_collections_abc']

Ex 14: uv as a faster pip and venv
pip install uv

uv --version
uv 0.13.15 (4beab0863 2026-12-12 x86_64-pc-windows-msvc)
(.uvenv) 

uv venv .uvenv
source /c/Users/Svitlana/Desktop/back/.uvenv/Scripts/activate
(.uvenv) 

uv pip install requests rich
Using Python 3.15.3 environment at: .uvenv
Resolved 9 packages in 1.20s
Prepared 9 packages in 1.09s
Installed 9 packages in 191ms
 + certifi==2026.11.20
 + charset-normalizer==3.5.3
 + idna==3.22
 + markdown-it-py==4.3.0
 + mdurl==0.1.2
 + pygments==2.21.0
 + requests==2.34.2
 + rich==15.0.0
 + urllib3==2.8.0
(.uvenv) 

uv pip list
Using Python 3.15.3 environment at: .uvenv
Package            Version
------------------ ----------
certifi            2026.11.20
charset-normalizer 3.5.3
idna               3.22
markdown-it-py     4.3.0
mdurl              0.1.2
pygments           2.21.0
requests           2.34.2
rich               15.0.0
urllib3            2.8.0
(.uvenv) 

uv pip freeze
Using Python 3.15.3 environment at: .uvenv
certifi==2026.11.20
charset-normalizer==3.5.3
idna==3.22
markdown-it-py==4.3.0
mdurl==0.1.2
pygments==2.21.0
requests==2.34.2
rich==15.0.0
urllib3==2.8.0
(.uvenv) 

deactivate

Time of install
pip 0m3.429s
uv (first run) 0m0.428s 
uv (second run) 0m0.438s

Ex 15: Project workflow (the modern way)
cd uv_demo

uv init
Initialized project `uv-demo`

uv add requests
Using CPython 3.15.3 interpreter at: C:\Users\Svitlana\AppData\Local\Python\pythoncore-3.15-64\python.exe
Creating virtual environment at: .venv
Resolved 6 packages in 548ms
      Built uv-demo @ file:///C:/Users/Svitlana/Desktop/back/uv_demo                                                                 
Prepared 1 package in 50ms
Installed 6 packages in 54ms
 + certifi==2026.11.20
 + charset-normalizer==3.5.3
 + idna==3.22
 + requests==2.34.2
 + urllib3==2.8.0
 + uv-demo==0.1.0 (from file:///C:/Users/Svitlana/Desktop/back/uv_demo)

 uv add --dev pytest
Resolved 12 packages in 623ms
      Built uv-demo @ file:///C:/Users/Svitlana/Desktop/back/uv_demo                                                                 
Prepared 6 packages in 1.16s
Uninstalled 1 package in 4ms
Installed 7 packages in 271ms
 + colorama==0.4.6
 + iniconfig==2.3.1
 + packaging==26.4
 + pluggy==1.7.0
 + pygments==2.21.0
 + pytest==9.2.0
 ~ uv-demo==0.1.0 (from file:///C:/Users/Svitlana/Desktop/back/uv_demo)

 cat pyproject.toml
[project]
name = "uv-demo"
version = "0.1.0"
description = "Add your description here"
readme = "README.md"
authors = [
    { name = "Svitlana", email = "vsvitlana11@gmail.com" }
]
requires-python = ">=3.15"
dependencies = [
    "requests>=2.34.2",
]

[project.scripts]
uv-demo = "uv_demo:main"

[build-system]
requires = ["uv_build>=0.13.15,<0.14.0"]
build-backend = "uv_build"

[dependency-groups]
dev = [
    "pytest>=9.2.0",
]

head -40 uv.lock
version = 1
revision = 5
requires-python = ">=3.15"

[[package]]
name = "certifi"
version = "2026.11.20"
source = { registry = "https://pypi.org/simple" }
sdist = { url = "https://files.pythonhosted.org/packages/51/33/4cd27639502f010084bcef7a2036391dd637439901341ce1a530f36f6e51/certifi-2026.11.20.tar.gz", hash = "sha256:af1cb240a8133f105aa52684a3a3258339d7f2fd0bd4e2812698ff5cf5588c4e", size = 128901, upload-time = "2026-11-20T23:37:49.522Z" }
wheels = [
    { url = "https://files.pythonhosted.org/packages/6d/39/5eec3296860b94ac20bb8ed807725b88f6adfab3f343df592afd975f5f86/certifi-2026.11.20-py3-none-any.whl", hash = "sha256:7422df25243767b9877031a2248cb14d09ddac9beee846f4cef3d5c9191d488f", size = 127913, upload-time = "2026-11-20T23:37:48.117Z" },
]

[[package]]
name = "charset-normalizer"
version = "3.5.3"
source = { registry = "https://pypi.org/simple" }
...

uv run python -c "import requests; print(requests.__version__)"
2.34.2

uv remove requests
Resolved 7 packages in 16ms
      Built uv-demo @ file:///C:/Users/Svitlana/Desktop/back/uv_demo                                                                 
Prepared 1 package in 38ms
Uninstalled 6 packages in 46ms
Installed 1 package in 12ms
 - certifi==2026.11.20
 - charset-normalizer==3.5.3
 - idna==3.22
 - requests==2.34.2
 - urllib3==2.8.0
 ~ uv-demo==0.1.0 (from file:///C:/Users/Svitlana/Desktop/back/uv_demo)

uv sync
Resolved 7 packages in 1ms
Checked 7 packages in 1ms

uv create pyproject.toml, uv.lock, and a .venv directory (after syncing or running commands that require the environment).

- pyproject.toml describes intended dependencies and project configuration.
- uv.lock records exact resolved dependency versions for reproducible installations.

uv put the venv in the project's root directory, inside .venv/ by default.

Ex 16: Managing Python versions
uv python list
cpython-3.16.0a2-windows-x86_64-none                 <download available>
cpython-3.16.0a2+freethreaded-windows-x86_64-none    <download available>
cpython-3.15.3-windows-x86_64-none                   C:\Users\Svitlana\AppData\Local\Python\pythoncore-3.15-64\python.exe
cpython-3.15.3-windows-x86_64-none                   C:\Users\Svitlana\AppData\Local\Python\bin\python3.exe
cpython-3.15.3-windows-x86_64-none                   C:\Users\Svitlana\AppData\Local\Python\bin\python3.15.exe
cpython-3.15.3-windows-x86_64-none                   C:\Users\Svitlana\AppData\Local\Python\bin\python.exe
cpython-3.15.3-windows-x86_64-none                   C:\Users\Svitlana\AppData\Local\Microsoft\WindowsApps\python3.exe
cpython-3.15.3-windows-x86_64-none                   C:\Users\Svitlana\AppData\Local\Microsoft\WindowsApps\python.exe
cpython-3.15.3-windows-x86_64-none                   <download available>
cpython-3.15.3+freethreaded-windows-x86_64-none      <download available>
cpython-3.14.11-windows-x86_64-none                  <download available>
cpython-3.14.11+freethreaded-windows-x86_64-none     <download available>
cpython-3.13.18-windows-x86_64-none                  <download available>
cpython-3.13.18+freethreaded-windows-x86_64-none     <download available>
cpython-3.12.16-windows-x86_64-none                  <download available>
cpython-3.11.18-windows-x86_64-none                  <download available>
cpython-3.10.22-windows-x86_64-none                  <download available>
cpython-3.9.25-windows-x86_64-none                   <download available>
cpython-3.8.20-windows-x86_64-none                   <download available>
pypy-3.12.15-windows-x86_64-none                     <download available>
pypy-3.11.17-windows-x86_64-none                     <download available>
pypy-3.10.16-windows-x86_64-none                     <download available>
pypy-3.9.19-windows-x86_64-none                      <download available>
pypy-3.8.16-windows-x86_64-none                      <download available>
graalpy-3.13.0-windows-x86_64-none                   <download available>
graalpy-3.12.0-windows-x86_64-none                   <download available>
graalpy-3.11.0-windows-x86_64-none                   <download available>
graalpy-3.10.0-windows-x86_64-none                   <download available>

uv python install 3.12
Installed Python 3.12.16 in 6.52s
 + cpython-3.12.16-windows-x86_64-none (python3.12.exe)

 uv run --python 3.12 python --version
Using CPython 3.12.16
error: The requested interpreter resolved to Python 3.12.16, which is incompatible with the project's Python requirement: `>=3.15`
       (from `project.requires-python`)

uv python pin 3.15
Pinned `.python-version` to `3.15`

cat .python-version
3.15