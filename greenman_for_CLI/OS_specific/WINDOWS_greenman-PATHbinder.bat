@echo off
set "SCRIPT_DIR=%~dp0"
set "MYDIR=%USERPROFILE%\bin"
if not exist "%MYDIR%" mkdir "%MYDIR%"
if exist "%SCRIPT_DIR%CLIgreenman.py" (
    set "PY_FILE=%SCRIPT_DIR%CLIgreenman.py"
) else (
    set "PY_FILE=%SCRIPT_DIR%..\CLIgreenman.py")
mklink "%MYDIR%\greenman.py" "%PY_FILE%"
echo @echo off > "%MYDIR%\greenman.bat"
echo python "%MYDIR%\greenman.py" %%* >> "%MYDIR%\greenman.bat"
setx PATH "%PATH%;%MYDIR%" >nul
greenman v --init
pause
