# CodeAlpha Secure Coding Review - Command Reference

## 📋 Quick Command Reference

### Initial Setup

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Generate secret key for .env
python -c "import secrets; print(f'SECRET_KEY={secrets.token_urlsafe(32)}')" > .env
```

---

## 🚀 Running Applications

### Vulnerable Application (for learning what NOT to do)
```bash
# Terminal 1
python vulnerable_app.py

# Access: http://127.0.0.1:5000
# Test credentials: admin / admin123
```

### Secure Application (best practices)
```bash
# Terminal 2
python secure_app.py

# Access: http://127.0.0.1:5001
# Test credentials: admin / admin123
```

---

## 🔍 Security Testing

### SQL Injection Tests (Vulnerable App Only)

```bash
# Test 1: Comment-out password check
# Username: admin' --
# Password: (anything)
# Result: Authentication bypass

# Test 2: Always-true condition
# Username: admin' OR '1'='1
# Password: (anything)
# Result: Authentication bypass

# Test 3: Search endpoint injection
# Query: ' OR '1'='1
# Result: Returns all users from database
```

### Using cURL for Testing

```bash
# SQL Injection test on vulnerable app
curl -X POST http://127.0.0.1:5000/login \
  -d "username=admin' OR '1'='1&password=test"

# Test secure version (should fail)
curl -X POST http://127.0.0.1:5001/login \
  -d "username=admin' OR '1'='1&password=test"

# Check security headers on secure app
curl -I http://127.0.0.1:5001/login
```

---

## 📊 Bandit Static Code Analysis

### Basic Bandit Scan

```bash
# Scan vulnerable app
bandit -r vulnerable_app.py

# Scan secure app
bandit -r secure_app.py

# Scan entire project
bandit -r .
```

### Advanced Bandit Reports

```bash
# Generate HTML report
bandit -r vulnerable_app.py -f html -o bandit_report.html

# Generate JSON report
bandit -r vulnerable_app.py -f json -o bandit_report.json

# Generate CSV report
bandit -r vulnerable_app.py -f csv -o bandit_report.csv

# Generate TXT report with severity levels
bandit -r vulnerable_app.py -f txt

# Show detailed output with line numbers
bandit -r vulnerable_app.py -ll
```

### Filtering Bandit Results

```bash
# Show only high severity issues
bandit -r vulnerable_app.py -ll

# Skip specific tests
bandit -r vulnerable_app.py -s B101,B601

# Show only specific test
bandit -r vulnerable_app.py -t B608
```

---

## 🗄️ Database Management

### View Database Contents

```bash
# View users table in vulnerable app
sqlite3 vulnerable_app.db "SELECT * FROM users;"

# View users table in secure app
sqlite3 secure_app.db "SELECT * FROM users;"

# Compare password storage
echo "=== VULNERABLE (Plaintext) ==="
sqlite3 vulnerable_app.db "SELECT username, password FROM users;"

echo "=== SECURE (Hashed) ==="
sqlite3 secure_app.db "SELECT username, password FROM users;"

# Export database to CSV
sqlite3 vulnerable_app.db ".mode csv" ".output users.csv" "SELECT * FROM users;" ".quit"
```

### Database Backup

```bash
# Backup vulnerable database
cp vulnerable_app.db vulnerable_app.db.backup

# Backup secure database
cp secure_app.db secure_app.db.backup

# Reset database
rm vulnerable_app.db
rm secure_app.db
python vulnerable_app.py  # Recreates database
```

---

## 🔐 Code Analysis

### Python Code Quality Tools

```bash
# Check code style (PEP 8)
pip install pylint
pylint vulnerable_app.py
pylint secure_app.py

# Find common Python issues
pip install flake8
flake8 vulnerable_app.py
flake8 secure_app.py

# Type checking
pip install mypy
mypy vulnerable_app.py
mypy secure_app.py
```

### Diff Comparison

```bash
# Compare vulnerable vs secure app
diff vulnerable_app.py secure_app.py

# Show unified diff format
diff -u vulnerable_app.py secure_app.py

# Compare and highlight differences
diff -y vulnerable_app.py secure_app.py
```

---

## 📖 Documentation

### View Reports

```bash
# View audit report (Linux/macOS)
cat audit_report.md

# View on Windows
type audit_report.md

# Open in default viewer
start audit_report.md  # Windows
open audit_report.md   # macOS
xdg-open audit_report.md  # Linux

# View with pagination
less audit_report.md
```

### Generate Markdown TOC (optional)

```bash
# Install markdown-toc
npm install -g markdown-toc

# Generate table of contents
markdown-toc -i README.md
```

---

## 🧪 Testing Workflows

### Complete Testing Workflow

```bash
# 1. Setup
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt

# 2. Create .env
echo "SECRET_KEY=$(python -c 'import secrets; print(secrets.token_urlsafe(32))')" > .env

# 3. Run security analysis
bandit -r vulnerable_app.py -f json -o bandit_vulnerable.json
bandit -r secure_app.py -f json -o bandit_secure.json

# 4. Test applications
# Terminal 1:
python vulnerable_app.py

# Terminal 2:
python secure_app.py

# Terminal 3:
# Test SQL injection on vulnerable app
curl -X POST http://127.0.0.1:5000/login -d "username=admin' OR '1'='1&password=test"

# Test parameterized query protection on secure app
curl -X POST http://127.0.0.1:5001/login -d "username=admin' OR '1'='1&password=test"

# 5. View results
echo "=== Vulnerability Summary ==="
grep -i "severity\|issue" bandit_vulnerable.json
```

---

## 🛠️ Troubleshooting Commands

### Common Issues

```bash
# Fix: Module not found errors
pip install -r requirements.txt --upgrade

# Fix: Port already in use
# Change port in app.run() calls or:
lsof -i :5000  # Find process using port 5000
kill -9 <PID>  # Kill the process

# Fix: Database locked error
rm *.db
python vulnerable_app.py  # Recreates fresh database

# Fix: Virtual environment issues
deactivate  # Exit venv
rm -rf venv  # Remove old venv
python -m venv venv  # Create new
source venv/bin/activate

# Fix: Permission denied
chmod +x *.py
python -m pip install --upgrade pip
```

### Debugging

```bash
# Run with verbose output
python vulnerable_app.py -v

# Check Flask debug information
FLASK_ENV=development python vulnerable_app.py

# Python version check
python --version
python -m pip --version

# Check installed packages
pip list
pip show flask
pip show bandit

# Verify requirements
pip check
```

---

## 📈 Performance & Analysis

### Code Metrics

```bash
# Line count
wc -l vulnerable_app.py secure_app.py

# Complexity analysis
pip install radon
radon cc vulnerable_app.py -a

# Documentation coverage
pip install interrogate
interrogate -vv vulnerable_app.py
```

### Version Control (if using Git)

```bash
# Initialize repository
git init

# Add files
git add .
git commit -m "Initial commit: CodeAlpha Secure Coding Review"

# Check what changed
git diff vulnerable_app.py secure_app.py

# View commit history
git log
```

---

## 🌐 Network Testing

### Check Application Availability

```bash
# Test vulnerable app endpoint
curl -s http://127.0.0.1:5000/ | head -20

# Test secure app endpoint
curl -s http://127.0.0.1:5001/ | head -20

# Check HTTP status codes
curl -o /dev/null -s -w "%{http_code}" http://127.0.0.1:5000/login

# View response headers
curl -I http://127.0.0.1:5001/login

# Test with verbose output
curl -v http://127.0.0.1:5000/login
```

### Port Testing

```bash
# Check if ports are open (Linux/macOS)
netstat -an | grep 5000
netstat -an | grep 5001

# On Windows
netstat -ano | findstr :5000
netstat -ano | findstr :5001

# Using lsof
lsof -i :5000
lsof -i :5001
```

---

## 📚 Learning Resources

### View Documentation

```bash
# Read main project README
cat README.md

# Read audit report
cat audit_report.md

# Read environment template
cat .env.example

# Read screenshot guide
cat screenshots/SCREENSHOTS.md

# View Flask documentation
python -c "import flask; print(flask.__file__)"

# View installed package info
pip show werkzeug
pip show flask
```

---

## 🔧 Advanced Commands

### Monitor Application Logs

```bash
# Run and capture output to file
python vulnerable_app.py > vulnerable.log 2>&1

# Run secure app and save logs
python secure_app.py > secure.log 2>&1

# Monitor logs in real-time
tail -f vulnerable.log
tail -f secure.log

# Analyze logs
grep "ERROR" vulnerable.log
grep "SQL" vulnerable.log
```

### Create Archive for Submission

```bash
# Create zip file
tar -czf CodeAlpha_SecureCodingReview.tar.gz \
  --exclude=venv \
  --exclude=*.db \
  --exclude=__pycache__ \
  .

# On Windows
powershell -Command "Compress-Archive -Path . -DestinationPath CodeAlpha_SecureCodingReview.zip"

# List archive contents
tar -tzf CodeAlpha_SecureCodingReview.tar.gz
```

### Generate Comprehensive Report

```bash
# Create combined analysis report
{
  echo "# CodeAlpha Security Analysis Report"
  echo "Generated: $(date)"
  echo ""
  echo "## Bandit Analysis"
  bandit -r vulnerable_app.py -f txt
  echo ""
  echo "## Code Comparison"
  diff -u vulnerable_app.py secure_app.py | head -100
} > analysis_report.txt
```

---

## 🎓 Quick Learning Commands

```bash
# Show first 50 lines of vulnerable app
head -50 vulnerable_app.py

# Show first 50 lines of secure app
head -50 secure_app.py

# Show SQL injection vulnerable code
grep -n "SELECT.*username" vulnerable_app.py

# Show SQL injection fix
grep -n "SELECT.*?" secure_app.py

# Show hardcoded secret
grep -n "secret_key" vulnerable_app.py

# Show environment-based secret
grep -n "os.getenv" secure_app.py

# Find all TODOs and comments
grep -i "todo\|fix\|hack\|vulnerable" vulnerable_app.py
```

---

## 💡 Pro Tips

```bash
# Create alias for quick app startup
alias vulnerable='cd CodeAlpha_SecureCodingReview && python vulnerable_app.py'
alias secure='cd CodeAlpha_SecureCodingReview && python secure_app.py'

# Create function for full test
test_all() {
  echo "Running Bandit analysis..."
  bandit -r vulnerable_app.py secure_app.py
  echo "Testing endpoints..."
  curl http://127.0.0.1:5000/
  curl http://127.0.0.1:5001/
}

# One-liner to start both apps
tmux new-session -d -s "app1" "python vulnerable_app.py" && \
tmux new-window -t "app1" "python secure_app.py" && \
tmux attach -t "app1"
```

---

## 📞 Help & Support

```bash
# Get command help
python vulnerable_app.py --help
bandit --help
flask --help

# Flask info
python -c "import flask; print(f'Flask version: {flask.__version__}')"

# Python modules used
grep "^import\|^from" vulnerable_app.py | sort | uniq

# Check for syntax errors
python -m py_compile vulnerable_app.py
python -m py_compile secure_app.py
```

---

**Last Updated:** 2024  
**Compatible With:** Python 3.7+, Flask 3.0+, Bandit 1.7.5+

For more information, see [README.md](README.md) or [audit_report.md](audit_report.md)
