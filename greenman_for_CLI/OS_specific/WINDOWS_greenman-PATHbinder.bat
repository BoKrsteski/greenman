@echo off
set "SCRIPT_DIR=%~dp0"
set "MYDIR=%USERPROFILE%\bin"
if exist "%SCRIPT_DIR%CLIgreenman.py" (
    set "PY_FILE=%SCRIPT_DIR%CLIgreenman.py") 
else (
    set "PY_FILE=%SCRIPT_DIR%..\CLIgreenman.py")
if not exist "%MYDIR%" mkdir "%MYDIR%"
copy /y "%PY_FILE%" "%MYDIR%\CLIgreenman.py" >nul
echo @echo off > "%MYDIR%\CLIgreenman.bat"
echo python "%MYDIR%\CLIgreenman.py" %%* >> "%MYDIR%\CLIgreenman.bat"
set "PATH=%PATH%;%MYDIR%"
setx PATH "%PATH%;%MYDIR%" >nul
greenman v --init
echo.
pause