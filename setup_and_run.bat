@echo off
echo 🚀 Setting up Mess Waste Management System...

:: Create folders
mkdir pages data models utils 2>nul

:: Install dependencies
pip install streamlit pandas numpy plotly scikit-learn pillow

:: Create empty files
type nul > models\__init__.py
type nul > utils\__init__.py

echo ✅ Setup complete!
echo 🎯 Starting app...
streamlit run app.py

pause