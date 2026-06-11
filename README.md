# CodeAlpha Secure Coding Review
## A Cybersecurity Internship Project

[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.7%2B-green.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0%2B-red.svg)](https://flask.palletsprojects.com/)
[![Security](https://img.shields.io/badge/Security-OWASP%20Top%2010-orange.svg)](https://owasp.org/Top10/)

---

## 📋 Project Overview

**CodeAlpha_SecureCodingReview** is a comprehensive cybersecurity internship project that demonstrates secure coding practices through hands-on vulnerability assessment and remediation. This project contains a **deliberately vulnerable Flask application** and a **fully remediated secure version**, along with professional security documentation suitable for a cybersecurity portfolio.

The project is designed to:
- ✅ Identify and analyze OWASP Top 10 vulnerabilities
- ✅ Demonstrate secure coding best practices
- ✅ Perform static security code analysis using Bandit
- ✅ Generate professional security audit reports
- ✅ Provide clear remediation guidance

### 🎯 Internship Learning Objectives
- Understand common web application vulnerabilities
- Learn secure coding practices in Python/Flask
- Practice vulnerability assessment and analysis
- Generate professional security documentation
- Develop cybersecurity skills for SOC/AppSec careers

---

## 🔍 Security Review Objectives

This project performs a complete security review workflow:

1. **Vulnerability Identification** - Identify intentional security flaws
2. **Risk Assessment** - Evaluate impact and exploitability
3. **Static Analysis** - Use automated tools (Bandit)
4. **Secure Coding** - Implement remediations
5. **Documentation** - Create professional audit reports
6. **Verification** - Test that vulnerabilities are fixed

---

## 🚨 Vulnerabilities Identified

### Critical Vulnerabilities (CVSS 9.0+)

#### 1. **SQL Injection** ⚠️ CRITICAL (CVSS: 9.8)
- **OWASP:** A03:2021 - Injection
- **CWE:** CWE-89
- **Impact:** Database compromise, data theft, authentication bypass
- **Location:** `/login` and `/search` endpoints

```python
# VULNERABLE
query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
c.execute(query)

# ATTACK
username: admin' OR '1'='1
Result: Authentication bypass
```

**Remediation:** Use parameterized queries
```python
# SECURE
c.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
```

---

### High Severity Vulnerabilities (CVSS 7.0-8.9)

#### 2. **Hardcoded Secret Key** 🔴 HIGH (CVSS: 8.1)
- **OWASP:** A02:2021 - Cryptographic Failures
- **CWE:** CWE-798
- **Impact:** Session hijacking, CSRF token forgery
- **Location:** Application initialization

```python
# VULNERABLE
app.secret_key = 'hardcoded_super_secret_key_12345'

# ATTACK
Attacker forges session cookies with admin privileges
```

**Remediation:** Use environment variables
```python
# SECURE
app.secret_key = os.getenv('SECRET_KEY', 'dev-key-change-in-production')
```

---

#### 3. **Debug Mode Enabled** 🔴 HIGH (CVSS: 7.5)
- **OWASP:** A09:2021 - Security Logging and Monitoring Failures
- **CWE:** CWE-215
- **Impact:** Information disclosure, system reconnaissance
- **Location:** Application configuration

```python
# VULNERABLE
app.debug = True

# ATTACK
Trigger error → Debugger interface + Stack traces + Source code visible
```

**Remediation:** Environment-based configuration
```python
# SECURE
app.debug = os.getenv('FLASK_ENV', 'production') == 'development'
```

---

#### 4. **Weak Authentication** 🔴 HIGH (CVSS: 8.2)
- **OWASP:** A02:2021 - Cryptographic Failures
- **CWE:** CWE-307
- **Impact:** Plaintext password exposure in database
- **Location:** User authentication

```python
# VULNERABLE
c.execute("INSERT INTO users VALUES (1, 'admin', 'admin123', 'admin')")  # Plaintext

# ATTACK
Database breach → All passwords immediately exposed
```

**Remediation:** Hash passwords with bcrypt
```python
# SECURE
hashed = generate_password_hash('admin123')
c.execute("INSERT INTO users VALUES (1, 'admin', ?, 'admin')", (hashed,))
```

---

### Medium Severity Vulnerabilities (CVSS 4.0-6.9)

#### 5. **Information Disclosure Through Errors** 🟡 MEDIUM (CVSS: 5.3)
- **OWASP:** A01:2021 - Broken Access Control
- **CWE:** CWE-209
- **Impact:** System reconnaissance, attack surface mapping
- **Location:** Error handlers

```python
# VULNERABLE
except Exception as e:
    error_msg = f"Database Error: {str(e)}"
    return error_msg  # Exposes database type, version, structure
```

**Remediation:** Generic user messages with detailed logging
```python
# SECURE
except Exception as e:
    app.logger.error(f"Error: {str(e)}")  # Log details
    return "An error occurred. Please try again."  # Generic message to user
```

---

## 🛠️ Security Tools Used

### Static Code Analysis
- **Bandit** - Python security issue scanner
- Manual code review
- OWASP vulnerability assessment

### Security Frameworks
- OWASP Top 10 2021
- CWE/SANS Top 25
- CVSS v3.1 scoring

### Technologies
- Python 3.7+
- Flask 3.0+
- SQLite database
- Werkzeug security library

---

## 📁 Project Structure

```
CodeAlpha_SecureCodingReview/
│
├── vulnerable_app.py          # Intentionally vulnerable Flask app
├── secure_app.py              # Remediated secure version
│
├── audit_report.md            # Comprehensive security audit report
├── README.md                  # This file
├── requirements.txt           # Python dependencies
│
└── screenshots/               # Security analysis screenshots
    ├── bandit_scan.png        # Bandit static analysis results
    ├── vulnerable_code.png    # SQL Injection vulnerability
    └── secure_code.png        # Secure parameterized query
```

---

## ⚙️ How to Run

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### 1. Clone/Setup Project
```bash
cd CodeAlpha_SecureCodingReview
```

### 2. Create Virtual Environment (Recommended)
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Create Environment Configuration
```bash
# Generate a secure random secret key
python -c "import secrets; print(f'SECRET_KEY={secrets.token_urlsafe(32)}')" > .env
```

### 5. Run Vulnerable Application
```bash
# Terminal 1
python vulnerable_app.py

# Access at: http://127.0.0.1:5000
# Test credentials: admin / admin123
```

### 6. Run Secure Application
```bash
# Terminal 2
python secure_app.py

# Access at: http://127.0.0.1:5001
# Test credentials: admin / admin123
```

---

## 🔐 Testing Vulnerabilities

### SQL Injection Attack (Vulnerable App Only)
```
URL: http://127.0.0.1:5000/login

Method 1: Comment-out password check
Username: admin' --
Password: anything
Result: Authentication bypass ✓

Method 2: Always-true condition
Username: admin' OR '1'='1
Password: anything
Result: Authentication bypass ✓

Method 3: Search endpoint
Query: ' OR '1'='1
Result: Returns all users in database ✓
```

### Verify Secure Version is Protected
```
URL: http://127.0.0.1:5001/login

Same payloads will fail ✓
Username is treated as literal text
Parameterized queries prevent injection
```

---

## 🔍 Bandit Static Analysis

### Run Security Scan on Vulnerable App
```bash
bandit -r vulnerable_app.py
```

**Expected Output:**
```
>> Issue: [B105:hardcoded_sql_string] Possible hardcoded SQL string
   Severity: MEDIUM   Confidence: HIGH
   Location: vulnerable_app.py:123

>> Issue: [B105:hardcoded_password] Hardcoded password string
   Severity: HIGH     Confidence: MEDIUM
   Location: vulnerable_app.py:12

>> Issue: [B608:hardcoded_sql_string] Possible hardcoded SQL string
   Severity: MEDIUM   Confidence: HIGH
   Location: vulnerable_app.py:156
```

### Run Bandit on Secure Version
```bash
bandit -r secure_app.py
```

**Expected Output:**
```
No issues identified of greater confidence than MEDIUM.
✓ All vulnerabilities remediated
```

---

## 📊 Remediation Summary

| Vulnerability | Severity | Status | Fix Method |
|---|---|---|---|
| SQL Injection | CRITICAL | ✅ Fixed | Parameterized Queries |
| Hardcoded Secrets | HIGH | ✅ Fixed | Environment Variables |
| Debug Mode | HIGH | ✅ Fixed | Env-based Config |
| Weak Auth | HIGH | ✅ Fixed | Password Hashing (Bcrypt) |
| Error Disclosure | MEDIUM | ✅ Fixed | Generic Messages + Logging |
| Missing Headers | MEDIUM | ✅ Fixed | Security Headers Middleware |

---

## 📚 Learning Outcomes

This project teaches you:

### Security Concepts
- ✅ OWASP Top 10 2021 vulnerabilities
- ✅ CWE (Common Weakness Enumeration)
- ✅ CVSS scoring methodology
- ✅ Risk assessment and prioritization

### Secure Coding Practices
- ✅ Parameterized queries (SQL injection prevention)
- ✅ Password hashing with bcrypt
- ✅ Environment-based configuration management
- ✅ Proper error handling
- ✅ Security headers implementation
- ✅ Input validation and sanitization

### Security Tools & Techniques
- ✅ Bandit static code analysis
- ✅ Manual vulnerability assessment
- ✅ Threat modeling
- ✅ Security testing methodology

### Professional Security Reporting
- ✅ Executive summaries
- ✅ Technical vulnerability analysis
- ✅ Risk assessment matrices
- ✅ Remediation recommendations
- ✅ Compliance mapping (OWASP, CWE)

---

## 🎓 Use Cases

### For Cybersecurity Interns
- Portfolio project demonstrating vulnerability analysis skills
- Interview preparation for AppSec roles
- Hands-on learning of OWASP principles
- Professional documentation examples

### For SOC Analysts
- Understanding application vulnerabilities
- Learning code review techniques
- Preparing for SIEM event analysis
- Threat assessment methodologies

### For Developers
- Learning secure coding practices
- Understanding common vulnerabilities
- Implementing security fixes
- Security code review training

### For Security Researchers
- Demonstrating exploitation techniques
- Educational vulnerability analysis
- Security awareness training material
- Proof-of-concept development

---

## 📖 Key Files Explained

### vulnerable_app.py
- **Purpose:** Demonstrates real-world web vulnerabilities
- **Vulnerabilities:** 5 critical/high severity issues
- **Educational Value:** Shows how NOT to code
- **Usage:** Learning what attacks look like

### secure_app.py
- **Purpose:** Shows how to properly remediate vulnerabilities
- **Remediations:** All 5+ vulnerabilities fixed
- **Educational Value:** Shows secure coding practices
- **Usage:** Learning best practices and patterns

### audit_report.md
- **Purpose:** Professional security audit documentation
- **Contents:** Executive summary, findings, risk assessment, recommendations
- **Format:** OWASP-compliant security report
- **Usage:** Portfolio piece, reference for report writing

### README.md
- **Purpose:** Project documentation and setup guide
- **Contents:** Overview, vulnerabilities, setup instructions, testing guide
- **Usage:** Project reference and user guide

---

## 🔗 OWASP Top 10 2021 Mapping

| OWASP Category | Our Vulnerability | Implementation |
|---|---|---|
| A01: Broken Access Control | Weak Authentication | Plaintext passwords |
| A02: Cryptographic Failures | Hardcoded Secrets | Environment variables |
| A02: Cryptographic Failures | Weak Passwords | Bcrypt hashing |
| A03: Injection | SQL Injection | Parameterized queries |
| A09: Security Logging | Debug Mode | Debug control |
| A09: Security Logging | Error Disclosure | Generic messages |

---

## 📋 Compliance & Standards

### Security Standards Covered
- ✅ OWASP Top 10 2021
- ✅ CWE/SANS Top 25
- ✅ CVSS v3.1 Scoring
- ✅ Secure SDLC principles

### Security Best Practices
- ✅ Input validation and sanitization
- ✅ Output encoding
- ✅ Authentication and session management
- ✅ Access control
- ✅ Cryptography and encryption
- ✅ Error handling and logging
- ✅ Security headers

---

## 🚀 Production Deployment Checklist

If this were to be deployed to production:

- [ ] Enable HTTPS/TLS
- [ ] Set strong, randomly generated SECRET_KEY
- [ ] Implement rate limiting (Fail2Ban, WAF)
- [ ] Add database encryption at rest
- [ ] Implement comprehensive logging
- [ ] Set up security monitoring and alerting
- [ ] Add Web Application Firewall (WAF)
- [ ] Implement account lockout mechanisms
- [ ] Add two-factor authentication (2FA)
- [ ] Regular security patches and updates
- [ ] Incident response plan
- [ ] Regular penetration testing

---

## 📚 Resources & References

### OWASP Resources
- [OWASP Top 10 2021](https://owasp.org/Top10/)
- [OWASP Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Injection_Prevention_Cheat_Sheet.html)
- [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [OWASP Session Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)

### Security References
- [CWE/SANS Top 25](https://cwe.mitre.org/top25/)
- [CVSS v3.1 Calculator](https://www.first.org/cvss/calculator/3.1)
- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)

### Technical Documentation
- [Flask Security Best Practices](https://flask.palletsprojects.com/en/security/)
- [Python SQLite Documentation](https://docs.python.org/3/library/sqlite3.html)
- [Werkzeug Security Utilities](https://werkzeug.palletsprojects.com/en/security/)
- [Bandit Documentation](https://bandit.readthedocs.io/)

### Educational Resources
- [PortSwigger Web Security Academy](https://portswigger.net/web-security)
- [OWASP WebGoat](https://owasp.org/www-project-webgoat/)
- [HackTheBox](https://www.hackthebox.com/)
- [TryHackMe](https://tryhackme.com/)

---

## 🤝 Contributing

This is an educational project. To improve it:
1. Add more vulnerabilities and remediations
2. Enhance the audit report template
3. Add additional security tools integration
4. Create video tutorials
5. Expand to other technologies (Node.js, Java, etc.)

---

## ⚖️ Legal Notice

**Educational Use Only**
This project is provided for educational purposes to teach secure coding and vulnerability assessment principles. The vulnerabilities are intentional and should never be used in any production system or to cause harm to others.

**Terms of Use:**
- For educational and training purposes only
- Do not use for unauthorized testing or hacking
- Respect applicable laws and regulations
- Obtain proper authorization before testing real systems

---

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

---

## 👤 Author

**Security Review Team**  
CodeAlpha Cybersecurity Internship Program

---

## 📞 Support & Questions

### Troubleshooting

**Port already in use:**
```bash
# Change port in app configuration
# vulnerable_app.py: app.run(port=5002)
# secure_app.py: app.run(port=5003)
```

**Database locked error:**
```bash
# Remove database and restart
rm *.db
python vulnerable_app.py
```

**Import errors:**
```bash
# Verify virtual environment is activated
# Reinstall requirements
pip install -r requirements.txt --force-reinstall
```

---

## 🎯 Career Path Integration

### For SOC Analysts
- Understand application vulnerabilities from a monitoring perspective
- Learn what indicators of compromise to look for
- Develop skills for application security incident response

### For AppSec Engineers
- Portfolio project for job applications
- Demonstrates vulnerability assessment skills
- Shows understanding of remediation techniques

### For Penetration Testers
- Example of web application testing
- Proof-of-concept development template
- Security report writing samples

### For Software Developers
- Learn to write secure code
- Understand vulnerability impacts
- Implement security best practices

---

## 🏆 Key Achievements

✅ Comprehensive vulnerability identification  
✅ Professional audit report generation  
✅ Complete vulnerability remediation  
✅ Security tool integration (Bandit)  
✅ OWASP Top 10 compliance  
✅ Production-ready secure code  
✅ Interview-quality documentation  

---

## 📈 Version History

**v1.0 (Current)**
- Initial release
- 5 major vulnerabilities identified and remediated
- Comprehensive audit report
- Professional documentation
- Bandit integration

---

## 🔐 Security Disclaimer

**IMPORTANT:** This application contains intentional security vulnerabilities for educational purposes. **DO NOT** use any code from this project in production. This project is for learning purposes only.

If you deploy similar vulnerable code in production, you assume all responsibility for any security incidents or data breaches that may occur.

---

**Last Updated:** 2024  
**Status:** ✅ Complete and Ready for Production Learning  
**Audience:** Cybersecurity Interns, Security Professionals, Developers

---

For the complete security analysis, see [audit_report.md](audit_report.md)

Happy Learning! 🎓🔐
