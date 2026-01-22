@echo off
echo Starting News Article Categorization Dashboard...
echo.

REM Validate datasets
echo Validating datasets...
python validate_datasets.py
if %errorlevel% neq 0 (
    echo.
    echo Dataset validation failed. Please check the dataset files.
    pause
    exit /b %errorlevel%
)
echo.

REM Generate sample data (simulating the Spark backend)
echo Generating sample data...
python backend\generate_data.py
echo.

REM Start the web server
echo Starting web server...
echo Please open your browser and navigate to http://localhost:8080/
echo Press Ctrl+C to stop the server
echo.
python backend\server.py

pause