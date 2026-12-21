@echo off
where python3 >nul 2>&1
if %errorlevel% neq 0 (
    echo In order to run greenman, you must have python3 installed!
    powershell -NoProfile -Command "$h=[char]27; Write-Host -NoNewline (\"${h}]8;;https://www.python.org/downloads/${h}\Get it here${h}]8;;${h}\")"
    pause
    exit /b
)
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
