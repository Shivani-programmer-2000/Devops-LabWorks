## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Shiva-programmer-2008/my-python-app.git

2. **Navigate to the project directory**
    ```bash
   cd repository-name
   
3. **Install dependencies: If you have a requirements.txt file**
   ```bash
   pip install -r requirements.txt
4. **Run the Application**
   ```bash
   python your_script.py


## Usage
**Provide examples and code snippets for using your application. For instance**
         
         
         python your_script.py --option value


# JENKINS
**Steps:**
1. **Building the files required: app.py: flask code, requirements.txt: contains required libraries, JenkinFile: contains commands to be run in Jenkins, test_app.py: code to test app.py file.**
2. **Create a new item in Jenkins with the desired name in Pipeline item type.**
3. **Select GitHub hook trigger for GITScm polling**
4. **Select Pipeline script from SCM in the pipeline section**
5. **Paste the github repository url that contains all teh required files**
6. **Save the configurations**
7. **Build now & visualize the console output.**

## HOW TO FIND PYTHON PATH AND PIP PATH

Microsoft Windows [Version 10.0.22631.4249]
(c) Microsoft Corporation. All rights reserved.

C:\Users\Windows>where python
C:\Users\Windows\AppData\Local\Programs\Python\Python312\python.exe
C:\Users\Windows\AppData\Local\Microsoft\WindowsApps\python.exe

Microsoft Windows [Version 10.0.22631.4249]
(c) Microsoft Corporation. All rights reserved.

C:\Users\Windows>curl https://bootstrap.pypa.io/get-pip.py -o get-pip.py
  % Total    % Received % Xferd  Average Speed   Time    Time     Time  Current
                                 Dload  Upload   Total   Spent    Left  Speed
100 2213k  100 2213k    0     0   690k      0  0:00:03  0:00:03 --:--:--  690k

C:\Users\Windows>python get-pip.py
WARNING: Ignoring invalid distribution ~ip (C:\Users\Windows\AppData\Local\Programs\Python\Python312\Lib\site-packages)
WARNING: Ignoring invalid distribution ~ip (C:\Users\Windows\AppData\Local\Programs\Python\Python312\Lib\site-packages)
Collecting pip
  Downloading pip-24.2-py3-none-any.whl.metadata (3.6 kB)
Downloading pip-24.2-py3-none-any.whl (1.8 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 1.8/1.8 MB 2.3 MB/s eta 0:00:00
WARNING: Ignoring invalid distribution ~ip (C:\Users\Windows\AppData\Local\Programs\Python\Python312\Lib\site-packages)
Installing collected packages: pip
  Attempting uninstall: pip
    Found existing installation: pip 23.3.1
    Uninstalling pip-23.3.1:
      Successfully uninstalled pip-23.3.1
WARNING: Ignoring invalid distribution ~ip (C:\Users\Windows\AppData\Local\Programs\Python\Python312\Lib\site-packages)
Successfully installed pip-24.2

C:\Users\Windows>where pip
C:\Users\Windows\AppData\Local\Programs\Python\Python312\Scripts\pip.exe


![Screenshot 2024-10-25 224910](https://github.com/user-attachments/assets/4d78a37e-8010-444a-ac51-c4805de892af)
