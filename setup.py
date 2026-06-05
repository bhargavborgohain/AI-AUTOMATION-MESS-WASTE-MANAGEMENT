import os
import subprocess
import sys

def setup_project():
    print("🚀 Setting up Mess Waste Management System...\n")
    
    # Create directories
    directories = ['pages', 'data', 'models', 'utils']
    
    for dir in directories:
        os.makedirs(dir, exist_ok=True)
        print(f"✅ Created folder: {dir}/")
    
    # Create __init__.py files
    for dir in ['models', 'utils']:
        init_file = os.path.join(dir, '__init__.py')
        open(init_file, 'a').close()
        print(f"✅ Created: {init_file}")
    
    # Install requirements
    print("\n📦 Installing dependencies...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    
    print("\n✅ Setup complete!")
    print("🎯 Run the app with: streamlit run app.py")

if __name__ == "__main__":
    setup_project()