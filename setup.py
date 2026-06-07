#!/usr/bin/env python
"""
Quick start script to set up the project
Run with: python setup.py
"""
import os
import sys
import subprocess
from pathlib import Path

def run_command(cmd, cwd=None):
    """Run a shell command"""
    try:
        result = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"Error: {result.stderr}")
            return False
        print(result.stdout)
        return True
    except Exception as e:
        print(f"Failed to run command: {e}")
        return False

def setup_backend():
    """Set up backend"""
    print("\n" + "="*60)
    print("SETTING UP BACKEND")
    print("="*60)
    
    backend_dir = Path("backend")
    
    # Copy .env file
    env_file = backend_dir / ".env"
    env_example = backend_dir / ".env.example"
    if not env_file.exists() and env_example.exists():
        import shutil
        shutil.copy(env_example, env_file)
        print("✓ Created .env file")
    
    # Install dependencies
    print("\nInstalling Python dependencies...")
    if run_command(f"{sys.executable} -m pip install -r requirements.txt", cwd="backend"):
        print("✓ Backend dependencies installed")
        return True
    else:
        print("✗ Failed to install backend dependencies")
        return False

def setup_frontend():
    """Set up frontend"""
    print("\n" + "="*60)
    print("SETTING UP FRONTEND")
    print("="*60)
    
    frontend_dir = Path("frontend")
    
    # Copy .env file
    env_file = frontend_dir / ".env.local"
    env_example = frontend_dir / ".env.example"
    if not env_file.exists() and env_example.exists():
        import shutil
        shutil.copy(env_example, env_file)
        print("✓ Created .env.local file")
    
    # Install dependencies
    print("\nInstalling Node dependencies...")
    if run_command("npm install", cwd="frontend"):
        print("✓ Frontend dependencies installed")
        return True
    else:
        print("✗ Failed to install frontend dependencies")
        print("Run manually: cd frontend && npm install")
        return False

def main():
    """Main setup"""
    print("\n" + "="*60)
    print("MTSU STUDENT ANALYTICS - PROJECT SETUP")
    print("="*60)
    
    # Check prerequisites
    print("\nChecking prerequisites...")
    
    # Check Python
    print(f"✓ Python {sys.version.split()[0]}")
    
    # Setup backend
    if not setup_backend():
        print("\n⚠ Backend setup had issues, but you can continue")
    
    # Setup frontend
    setup_frontend()
    
    print("\n" + "="*60)
    print("SETUP COMPLETE!")
    print("="*60)
    print("\nNext steps:")
    print("1. Set up PostgreSQL database (create database mtsu_student_analytics)")
    print("2. Run seed data: cd backend && python seed.py")
    print("3. Start backend: cd backend && python run.py")
    print("4. Start frontend (in another terminal): cd frontend && npm start")
    print("5. Open http://localhost:3000 in your browser")

if __name__ == "__main__":
    main()
