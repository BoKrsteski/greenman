@echo off
set "SCRIPT_DIR=%~dp0"
set "MYDIR=%USERPROFILE%\bin"
if not exist "%MYDIR%" mkdir "%MYDIR%"
if exist "%SCRIPT_DIR%CLIgreenman.py" (
    set "PY_FILE=%SCRIPT_DIR%CLIgreenman.py"
) else (
    set "PY_FILE=%SCRIPT_DIR%..\CLIgreenman.py"
)
echo @echo off > "%MYDIR%\greenman.bat"
echo python "%PY_FILE%" %%* >> "%MYDIR%\greenman.bat"
echo %USERPATH% | findstr /i "%MYDIR%" >nul || setx PATH "%USERPATH%;%MYDIR%" >nul
call "%MYDIR%\greenman.bat" v --init
pause   
