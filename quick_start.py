#!/usr/bin/env python3
"""
Quick Start Guide for CodeAlpha Secure Coding Review
=====================================================

This script provides a quick reference and setup wizard for the project.
Usage: python quick_start.py
"""

import os
import subprocess
import sys
from pathlib import Path

def print_header(text):
    """Print formatted header"""
    print("\n" + "="*70)
    print(f"  {text}")
    print("="*70 + "\n")

def print_section(text):
    """Print formatted section"""
    print(f"\n>>> {text}\n")

def check_python_version():
    """Check if Python version is 3.7+"""
    if sys.version_info < (3, 7):
        print("❌ Python 3.7+ required. Current version:", sys.version)
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def create_venv():
    """Create virtual environment"""
    print_section("Creating Virtual Environment")
    try:
        subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
        print("✅ Virtual environment created")
        print("\nActivate with:")
        if os.name == 'nt':  # Windows
            print("  venv\\Scripts\\activate")
        else:  # macOS/Linux
            print("  source venv/bin/activate")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to create virtual environment")
        return False

def install_requirements():
    """Install Python packages"""
    print_section("Installing Dependencies")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], 
                      check=True)
        print("\n✅ All dependencies installed")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install requirements")
        return False

def create_env_file():
    """Create .env file with secret key"""
    print_section("Setting Up Environment Configuration")
    
    if Path(".env").exists():
        print("⚠️  .env file already exists, skipping")
        return True
    
    try:
        import secrets
        secret_key = secrets.token_urlsafe(32)
        
        with open(".env", "w") as f:
            f.write(f"FLASK_ENV=development\n")
            f.write(f"SECRET_KEY={secret_key}\n")
            f.write(f"DEBUG=False\n")
        
        print("✅ .env file created with secure SECRET_KEY")
        return True
    except Exception as e:
        print(f"❌ Failed to create .env file: {e}")
        return False

def init_databases():
    """Initialize databases"""
    print_section("Initializing Databases")
    
    try:
        print("Running vulnerable_app.py to initialize database...")
        # This will create vulnerable_app.db
        exec(open("vulnerable_app.py").read())
    except Exception as e:
        print(f"Note: Database initialization handled by app startup: {e}")
    
    print("✅ Databases will be created on first run")
    return True

def run_bandit_analysis():
    """Run Bandit security analysis"""
    print_section("Running Bandit Security Analysis")
    
    print("\n📊 Analyzing vulnerable_app.py...")
    try:
        subprocess.run(["bandit", "-r", "vulnerable_app.py"], check=False)
    except FileNotFoundError:
        print("⚠️  Bandit not found. Install with: pip install bandit")
        return False
    
    print("\n📊 Analyzing secure_app.py...")
    try:
        subprocess.run(["bandit", "-r", "secure_app.py"], check=False)
    except FileNotFoundError:
        return False
    
    return True

def show_quick_commands():
    """Show quick reference commands"""
    print_header("QUICK REFERENCE COMMANDS")
    
    commands = {
        "Setup & Installation": [
            ("Install dependencies", "pip install -r requirements.txt"),
            ("Create .env file", "python -c \"import secrets; print(f'SECRET_KEY={secrets.token_urlsafe(32)}')\" > .env"),
        ],
        "Run Applications": [
            ("Run vulnerable app", "python vulnerable_app.py  # http://127.0.0.1:5000"),
            ("Run secure app", "python secure_app.py  # http://127.0.0.1:5001"),
        ],
        "Security Analysis": [
            ("Bandit scan vulnerable", "bandit -r vulnerable_app.py"),
            ("Bandit scan secure", "bandit -r secure_app.py"),
            ("Bandit HTML report", "bandit -r vulnerable_app.py -f html -o report.html"),
        ],
        "Testing": [
            ("SQL Injection test", "curl -X POST http://127.0.0.1:5000/login -d \"username=admin' OR '1'='1&password=test\""),
            ("Check secure version", "curl -I http://127.0.0.1:5001/login"),
        ],
        "Database": [
            ("View vulnerable DB", "sqlite3 vulnerable_app.db \"SELECT * FROM users;\""),
            ("View secure DB", "sqlite3 secure_app.db \"SELECT username, password FROM users;\""),
        ],
    }
    
    for category, cmds in commands.items():
        print(f"\n📌 {category}:")
        for desc, cmd in cmds:
            print(f"   {desc}:")
            print(f"   $ {cmd}\n")

def show_vulnerability_summary():
    """Show vulnerability summary"""
    print_header("VULNERABILITY SUMMARY")
    
    vulnerabilities = [
        {
            "name": "SQL Injection",
            "severity": "🔴 CRITICAL (CVSS 9.8)",
            "location": "vulnerable_app.py - /login and /search endpoints",
            "test": "Username: admin' OR '1'='1"
        },
        {
            "name": "Hardcoded Secret Key",
            "severity": "🔴 HIGH (CVSS 8.1)",
            "location": "vulnerable_app.py - app.secret_key",
            "test": "Check source code"
        },
        {
            "name": "Debug Mode Enabled",
            "severity": "🔴 HIGH (CVSS 7.5)",
            "location": "vulnerable_app.py - app.debug = True",
            "test": "Trigger error on vulnerable app"
        },
        {
            "name": "Weak Authentication",
            "severity": "🔴 HIGH (CVSS 8.2)",
            "location": "vulnerable_app.py - Plaintext passwords",
            "test": "View vulnerable_app.db directly"
        },
        {
            "name": "Error Disclosure",
            "severity": "🟡 MEDIUM (CVSS 5.3)",
            "location": "vulnerable_app.py - Exception handlers",
            "test": "Trigger any error"
        }
    ]
    
    for i, vuln in enumerate(vulnerabilities, 1):
        print(f"\n{i}. {vuln['name']}")
        print(f"   Severity:  {vuln['severity']}")
        print(f"   Location:  {vuln['location']}")
        print(f"   Test:      {vuln['test']}")

def show_project_structure():
    """Show project structure"""
    print_header("PROJECT STRUCTURE")
    
    structure = """
CodeAlpha_SecureCodingReview/
│
├── vulnerable_app.py              # ⚠️  Intentionally vulnerable Flask app
├── secure_app.py                  # ✅ Remediated secure version
│
├── audit_report.md                # 📋 Comprehensive security audit
├── README.md                      # 📖 Project documentation
├── requirements.txt               # 📦 Python dependencies
├── .env.example                   # ⚙️  Environment configuration template
│
└── screenshots/
    ├── SCREENSHOTS.md             # 📸 Screenshot guide
    ├── bandit_scan.png            # (Add after running analysis)
    ├── vulnerable_code.png        # (Add after testing)
    └── secure_code.png            # (Add after comparison)

Key Files:
  • vulnerable_app.py   - 5 security vulnerabilities (educational)
  • secure_app.py       - All vulnerabilities fixed with best practices
  • audit_report.md     - Professional security audit report
  • README.md          - Complete setup and learning guide
"""
    
    print(structure)

def main():
    """Main quick start wizard"""
    print_header("CodeAlpha Secure Coding Review - Quick Start")
    
    print("""
This wizard will help you set up and run the project.

What would you like to do?
1. Run setup wizard (venv + dependencies)
2. Show quick reference commands
3. Show vulnerability summary
4. Show project structure
5. Run security analysis (Bandit)
6. Exit

Choose option (1-6): """)
    
    choice = input().strip()
    
    if choice == "1":
        print_header("SETUP WIZARD")
        if not check_python_version():
            sys.exit(1)
        
        steps = [
            ("Create Virtual Environment", create_venv),
            ("Install Requirements", install_requirements),
            ("Setup Environment", create_env_file),
        ]
        
        for step_name, step_func in steps:
            print_section(step_name)
            if not step_func():
                print(f"❌ Setup failed at: {step_name}")
                sys.exit(1)
        
        print_header("SETUP COMPLETE!")
        print("""
✅ Your environment is ready!

Next steps:
1. Activate virtual environment:
   - Windows: venv\\Scripts\\activate
   - macOS/Linux: source venv/bin/activate

2. Run the vulnerable application:
   python vulnerable_app.py

3. In another terminal, run the secure version:
   python secure_app.py

4. Read the audit report:
   cat audit_report.md

5. Run security analysis:
   bandit -r vulnerable_app.py

Happy learning! 🔐
        """)
    
    elif choice == "2":
        show_quick_commands()
    
    elif choice == "3":
        show_vulnerability_summary()
    
    elif choice == "4":
        show_project_structure()
    
    elif choice == "5":
        if check_python_version():
            run_bandit_analysis()
    
    elif choice == "6":
        print("Goodbye! 👋")
        sys.exit(0)
    
    else:
        print("Invalid option!")
        sys.exit(1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nInterrupted by user. Goodbye! 👋")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        sys.exit(1)
