```bat
@echo off
setlocal

title Greenman Setup

set "SCRIPT_DIR=%~dp0"
set "MYDIR=%USERPROFILE%\bin"

echo.
echo  GREENMAN - Setup
echo  ----------------
echo.

:: Check Python installation
python --version >nul 2>&1

if errorlevel 1 (
    echo Python was not found. Trying to install it...

    where winget >nul 2>&1

    if errorlevel 1 (
        echo.
        echo ERROR: WinGet is not available.
        echo Please install Python manually:
        echo https://www.python.org/downloads/
        pause
        exit /b 1
    )

    winget install 9NQ7512CXL7T -e --accept-package-agreements --accept-source-agreements

    if errorlevel 1 (
        echo.
        echo Python installation failed.
        pause
        exit /b 1
    )

    echo.
    echo Python was installed. Please restart the setup.
    pause
    exit /b 0
    )

echo Python found.

if not exist "%MYDIR%" (
    mkdir "%MYDIR%"
)
if exist "%SCRIPT_DIR%CLIgreenman.py" (
    set "PY_FILE=%SCRIPT_DIR%CLIgreenman.py"
) else if exist "%SCRIPT_DIR%..\CLIgreenman.py" (
    set "PY_FILE=%SCRIPT_DIR%..\CLIgreenman.py"
) else (
    echo.
    echo ERROR: CLIgreenman.py could not be found.
    pause
    exit /b 1
)
(
    echo @echo off
    echo python "%PY_FILE%" %%*
) > "%MYDIR%\greenman.bat"

echo %PATH% | findstr /i /c:"%MYDIR%" >nul

if errorlevel 1 (
    echo Adding Greenman to PATH...
    setx PATH "%PATH%;%MYDIR%" >nul
)

echo.
echo Greenman has been installed!
echo You can now use the 'greenman' command.
echo.

call "%MYDIR%\greenman.bat" v --init

pause
endlocal
```