@echo off
color 2
echo "[*] WARNING: This script need a PyInstaller environment to run. Please make sure you have installed PyInstaller and added it to your PATH."

python -m pyinstaller --onefile src\FullCLI.py

echo ##### #   # #     #         #### #     #
echo #     #   # #     #        #     #     #
echo ####  #   # #     #        #     #     #
echo #     #   # #     #        #     #     #
echo #      ###  ##### #####     #### ##### # By jarvstroy
echo Github: github.com/jarvprojectworks
pause