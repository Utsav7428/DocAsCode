@echo off
echo Starting Automated Docs-as-Code Migration...

:: Check if an input file is provided
if "%~1"=="" (
    echo Usage: convert.bat [input_file.docx]
    exit /b 1
)

:: Run the Python parser script
python migrate.py "%~1"

pause
