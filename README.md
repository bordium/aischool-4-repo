# AI School 4 Repository

## Introduction

This is the repository for AI School 4, where we will be teaching you about scripting, CNNs, and deployment. In this repository, you will find two directories. scripts and djangotutorial. Scripts is where you can download the script to install git. If git is already installed, you do not need to run the script.

## Installing git with scripts

1. Install the script into a known directory (e.g. /user/downloads). Make sure that it is correct for your OS (Linux/MacOS/Windows)
    * For Windows, it is easier to just download git online through the website: **https://git-scm.com/**, the .ps1 file is just for reference
2. After the script is installed, open a terminal and cd to the file directory **(shown in class)**
3. For MacOS/Linux computers, you must set permissions to the file to be executable using chmod.
    * For MacOS: `chmod +x git-mac.sh`
    * For Linux: `chmod +x git-linux.sh`
4. Run the script on your computer.
    * **NOTE: DO NOT RUN UNKNOWN SCRIPTS ON YOUR COMPUTER. WE WILL GO OVER THE SCRIPT IN CLASS TO PROVE ITS SAFETY**

## Using git to pull the repository

1. After the git installation is complete, we must now pull the repository with git.
2. Navigate to a directory of your choice (where you want the cloned directory to be) using cd
3. Then, run `git clone https://github.com/bordium/aischool-4-repo.git`
4. Wait until the repository is cloned, then type `cd ./aischool-4-repo`

## Setting up your Python Virtual Environment

1. Make sure you have Python installed on your local machine.
    * If you don't, go on https://www.python.org/ and download the latest stable version
2. Go into the aischool-4-repo directory and run the command:
    * For windows: `python -m venv ./`
    * For MacOS/Linux: `python3 -m venv ./`
        * -m is the module command
        * venv stands for virtual environment. The importance will be explained in class.
        * ./ is the relative path (to this directory)
3. After the virtual environment is setup up, we must now load it.
    * For Windows, type `./Scripts/activate.ps1`
    * For MacOS/Linux, type `source ./bin/activate`
4. Now, go ahead and run `pip install -r requirements.txt`
    * This will install all the required modules for this repository. 
    * It will take some time, so we will do this at the beginning of the session.
