# Screenshots - Security Analysis Evidence

This directory contains screenshots demonstrating the security analysis and vulnerability assessment.

## Files to Include

### 1. bandit_scan.png
**Purpose:** Static security analysis results  
**How to Generate:**
```bash
bandit -r vulnerable_app.py -f txt > bandit_vulnerable.txt
bandit -r secure_app.py -f txt > bandit_secure.txt
```

**What Should Show:**
- Bandit output showing HIGH/MEDIUM severity issues in vulnerable_app.py
- No critical issues in secure_app.py
- Issue locations and descriptions
- Severity levels and confidence ratings

**Expected Issues Found:**
- B105: Hardcoded password in vulnerable_app.py
- B608: Hardcoded SQL string
- B607: Possible partial path traversal

---

### 2. vulnerable_code.png
**Purpose:** SQL Injection vulnerability demonstration  
**How to Capture:**

1. Start vulnerable app: `python vulnerable_app.py`
2. Open http://127.0.0.1:5000/login in browser
3. Test SQL injection:
   - Username: `admin' OR '1'='1`
   - Password: anything
4. Screenshot the successful login (vulnerability confirmed)

**What Should Show:**
- Login form with SQL injection payload
- Dashboard appearing after injection
- URL bar showing port 5000
- Browser developer tools showing network request (optional)

---

### 3. secure_code.png
**Purpose:** Secure remediation with parameterized queries  
**How to Capture:**

1. Show the secure_app.py code snippet:
```python
# SECURE: Parameterized query using ? placeholders
c.execute("SELECT * FROM users WHERE username = ? AND password = ?", 
          (username, password))
```

2. Also show comparative view:
   - VULNERABLE code (left side)
   - SECURE code (right side)
   - Differences highlighted

**What Should Show:**
- Side-by-side comparison of vulnerable vs secure code
- Clear difference in query construction
- Parameterized query implementation
- Comments explaining the security benefit

---

## Additional Screenshots to Consider

### 4. vulnerable_app_login.png
- Vulnerable Flask application login page
- Warning message about vulnerabilities
- Test credentials displayed

### 5. secure_app_login.png
- Secure version login page
- "✓ SECURE" badge
- Green color scheme indicating secure status

### 6. bandit_detailed.png
- Detailed Bandit output showing all issues
- Issue descriptions
- Line numbers and severity levels

### 7. database_comparison.png
- Vulnerable: Plaintext passwords in database
- Secure: Hashed passwords in database
- SQL query results showing both

### 8. error_message_comparison.png
- Vulnerable: Full error stack trace exposed
- Secure: Generic error message
- Shows information disclosure difference

### 9. security_headers_test.png
- HTTP response headers from vulnerable app (missing headers)
- HTTP response headers from secure app (security headers present)
- Headers comparison

### 10. sql_injection_attack_demo.png
- Browser showing SQL injection payload in login form
- Network tab showing the injected query
- Successful authentication after injection

---

## How to Take Professional Screenshots

### On Windows
```bash
# Use built-in Snip & Sketch
Win + Shift + S

# Or use Print Screen
Print Screen
```

### On macOS
```bash
# Full screen
Cmd + Shift + 3

# Selection
Cmd + Shift + 4
```

### On Linux
```bash
# Using gnome-screenshot
gnome-screenshot

# Or using import command
import screenshot.png
```

---

## Organizing Screenshots

1. **Save with descriptive names:**
   - `bandit_scan.png`
   - `vulnerable_code.png`
   - `secure_code.png`

2. **Reference in reports:**
   ```markdown
   ![SQL Injection Vulnerability](screenshots/vulnerable_code.png)
   ![Secure Remediation](screenshots/secure_code.png)
   ```

3. **Use in presentations:**
   - Create slideshow with evidence
   - Add annotations and highlighting
   - Include brief captions

---

## Creating Professional Screenshots

### Best Practices

1. **Resolution:** 1920x1080 or higher
2. **Clarity:** Use high contrast, readable text
3. **Sensitivity:** Don't expose real credentials
4. **Focus:** Zoom in on relevant code sections
5. **Consistency:** Use same browser/fonts for all

### Tools for Enhancement
- **Snagit** - Professional screenshot tool
- **Lightshot** - Quick sharing and annotation
- **ShareX** - Advanced features and automation
- **GIMP** - Open-source image editing

### Adding Annotations
- Highlight vulnerable lines
- Add arrows pointing to issues
- Include explanatory text boxes
- Use colors to emphasize severity

---

## Bandit Output Example

Run this command to generate a text report:

```bash
bandit -r vulnerable_app.py -f txt

# Output shows:
# [!] bandit skipped issue: too few statements
# >> Issue: [B105:hardcoded_sql_string] Possible SQL query
#    Severity: MEDIUM   Confidence: HIGH
#    Location: ./vulnerable_app.py:77

# [!] bandit skipped issue: too few statements (1 total, 0 filtered)
# >> Issue: [B608:hardcoded_sql_string] Possible hardcoded SQL string
#    Severity: MEDIUM   Confidence: MEDIUM
#    Location: ./vulnerable_app.py:123
```

---

## Exporting Results

### Generate HTML Report
```bash
bandit -r vulnerable_app.py -f html -o bandit_report.html
```

### Generate JSON Report
```bash
bandit -r vulnerable_app.py -f json -o bandit_report.json
```

### Generate CSV Report
```bash
bandit -r vulnerable_app.py -f csv -o bandit_report.csv
```

---

## Portfolio Presentation

When presenting this project:

1. **Show the vulnerability:** Live demo or screenshot
2. **Explain the impact:** CVSS score and consequences
3. **Demonstrate the attack:** Payload or exploitation steps
4. **Show the fix:** Secure code comparison
5. **Verify remediation:** Screenshot showing fix works

---

## Screenshot Checklist

- [ ] Bandit scan on vulnerable_app.py showing issues
- [ ] Bandit scan on secure_app.py showing clean results
- [ ] SQL injection payload test successful
- [ ] Secure version rejecting injection payload
- [ ] Code comparison (vulnerable vs secure)
- [ ] Database comparison (plaintext vs hashed)
- [ ] Security headers present in secure version
- [ ] Error messages (generic vs detailed)
- [ ] Application running on correct ports

---

**Note:** Replace `.png` files with actual screenshots when available. These are placeholder descriptions for the portfolio project.

For interview purposes, have screenshots ready demonstrating your security analysis methodology.

---
