"""
Vulnerable Flask Application - Educational Purposes Only
======================================================
This application intentionally contains security vulnerabilities for educational and demonstration purposes.
DO NOT USE IN PRODUCTION.

Vulnerabilities:
1. Hardcoded Secret Key (CWE-798)
2. SQL Injection (CWE-89) (OWASP A03:2021)
3. Debug Mode Enabled (CWE-215)
4. Weak Authentication
5. No Input Validation
"""

from flask import Flask, render_template_string, request, jsonify
import sqlite3
import os

# ===== VULNERABILITY 1: Hardcoded Secret Key =====
# RISK: Attackers can forge session tokens and hijack user sessions
# CWE-798: Use of Hard-coded Password
app = Flask(__name__)
app.secret_key = 'hardcoded_super_secret_key_12345'  # VULNERABLE: Never hardcode secrets!

# ===== VULNERABILITY 2: Debug Mode Enabled =====
# RISK: Exposes sensitive information, stack traces, and application internals
# CWE-215: Information Exposure Through Debug Information
app.debug = True  # VULNERABLE: Debug mode should NEVER be enabled in production

# Database setup
DATABASE = 'vulnerable_app.db'

def get_db_connection():
    """Create database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize database with sample users"""
    if not os.path.exists(DATABASE):
        conn = get_db_connection()
        c = conn.cursor()
        
        # Create users table
        c.execute('''CREATE TABLE users
                     (id INTEGER PRIMARY KEY, username TEXT, password TEXT, role TEXT)''')
        
        # Insert sample data
        c.execute("INSERT INTO users VALUES (1, 'admin', 'admin123', 'admin')")
        c.execute("INSERT INTO users VALUES (2, 'user1', 'password1', 'user')")
        c.execute("INSERT INTO users VALUES (3, 'user2', 'password2', 'user')")
        
        conn.commit()
        conn.close()

# Initialize database on startup
init_db()

# ===== HTML Templates =====
LOGIN_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Vulnerable Login - CodeAlpha Review</title>
    <style>
        body { font-family: Arial, sans-serif; background: #f4f4f4; margin: 0; padding: 20px; }
        .container { max-width: 400px; margin: 50px auto; background: white; padding: 30px; 
                    border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        h1 { color: #333; text-align: center; }
        .form-group { margin-bottom: 15px; }
        label { display: block; margin-bottom: 5px; font-weight: bold; color: #555; }
        input { width: 100%; padding: 10px; border: 1px solid #ddd; border-radius: 4px; 
               box-sizing: border-box; font-size: 14px; }
        button { width: 100%; padding: 12px; background: #d32f2f; color: white; 
                border: none; border-radius: 4px; font-size: 16px; cursor: pointer; 
                font-weight: bold; }
        button:hover { background: #b71c1c; }
        .warning { color: #d32f2f; font-size: 12px; margin-top: 20px; text-align: center; }
        .info { background: #fff3cd; padding: 10px; border-radius: 4px; margin-bottom: 15px; }
    </style>
</head>
<body>
    <div class="container">
        <h1>⚠️ Vulnerable Login Portal</h1>
        <div class="info">
            <strong>Test Credentials:</strong><br>
            Username: admin | Password: admin123<br>
            Username: user1 | Password: password1
        </div>
        <form method="POST" action="/login">
            <div class="form-group">
                <label for="username">Username:</label>
                <input type="text" id="username" name="username" required>
            </div>
            <div class="form-group">
                <label for="password">Password:</label>
                <input type="password" id="password" name="password" required>
            </div>
            <button type="submit">Login</button>
        </form>
        <div class="warning">
            ⚠️ This application contains intentional vulnerabilities for educational purposes only.
        </div>
    </div>
</body>
</html>
'''

DASHBOARD_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Vulnerable Dashboard</title>
    <style>
        body { font-family: Arial, sans-serif; background: #f4f4f4; margin: 0; padding: 20px; }
        .container { max-width: 800px; margin: 20px auto; background: white; padding: 30px; 
                    border-radius: 8px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        h1 { color: #333; }
        .user-info { background: #e3f2fd; padding: 15px; border-radius: 4px; margin-bottom: 20px; }
        .search-section { margin-bottom: 20px; }
        input { padding: 10px; border: 1px solid #ddd; border-radius: 4px; width: 300px; }
        button { padding: 10px 20px; background: #2196F3; color: white; border: none; 
                border-radius: 4px; cursor: pointer; }
        table { width: 100%; border-collapse: collapse; }
        th, td { padding: 12px; text-align: left; border-bottom: 1px solid #ddd; }
        th { background: #f5f5f5; font-weight: bold; }
        tr:hover { background: #f9f9f9; }
        .warning { color: #d32f2f; font-size: 14px; margin: 10px 0; }
        a { color: #2196F3; text-decoration: none; }
        a:hover { text-decoration: underline; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Dashboard</h1>
        <div class="user-info">
            <strong>Welcome, {{ username }}!</strong><br>
            Role: {{ role }}
        </div>
        
        <div class="search-section">
            <h2>Search Users</h2>
            <form method="GET" action="/search">
                <input type="text" name="query" placeholder="Enter username to search..." required>
                <button type="submit">Search</button>
            </form>
            <div class="warning">
                ⚠️ This search is vulnerable to SQL Injection! Try: admin' OR '1'='1
            </div>
        </div>
        
        <h2>Users Database</h2>
        <table>
            <tr>
                <th>ID</th>
                <th>Username</th>
                <th>Password</th>
                <th>Role</th>
            </tr>
            {% for user in users %}
            <tr>
                <td>{{ user['id'] }}</td>
                <td>{{ user['username'] }}</td>
                <td>{{ user['password'] }}</td>
                <td>{{ user['role'] }}</td>
            </tr>
            {% endfor %}
        </table>
        
        <br>
        <a href="/logout">Logout</a>
    </div>
</body>
</html>
'''

ERROR_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Error</title>
    <style>
        body { font-family: Arial, sans-serif; background: #f4f4f4; padding: 20px; }
        .container { max-width: 600px; margin: 50px auto; background: #ffebee; padding: 20px; 
                    border-radius: 8px; border-left: 4px solid #d32f2f; }
        h1 { color: #d32f2f; }
        pre { background: #f5f5f5; padding: 15px; border-radius: 4px; overflow-x: auto; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Error</h1>
        <p>{{ error_message }}</p>
        <p><a href="/login">Back to Login</a></p>
    </div>
</body>
</html>
'''

# ===== ROUTES =====

@app.route('/')
def index():
    """Home page - redirects to login"""
    return login_page()

@app.route('/login', methods=['GET', 'POST'])
def login_page():
    """Login endpoint"""
    if request.method == 'GET':
        return render_template_string(LOGIN_TEMPLATE)
    
    # ===== VULNERABILITY 3: No Input Validation =====
    # RISK: Application doesn't validate or sanitize user input
    username = request.form.get('username', '')
    password = request.form.get('password', '')
    
    if not username or not password:
        error_msg = "Username and password are required"
        return render_template_string(ERROR_TEMPLATE, error_message=error_msg), 400
    
    # ===== VULNERABILITY 4: SQL Injection (CWE-89 - OWASP A03:2021) =====
    # RISK: User input is concatenated directly into SQL query
    # This allows attackers to execute arbitrary SQL commands
    # ATTACK: username: admin' -- or admin' OR '1'='1
    try:
        conn = get_db_connection()
        c = conn.cursor()
        
        # VULNERABLE: Direct string concatenation allows SQL injection
        query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
        print(f"[DEBUG] Executing query: {query}")  # VULNERABLE: Logging sensitive queries
        
        c.execute(query)
        user = c.fetchone()
        conn.close()
        
        if user:
            return render_template_string(
                DASHBOARD_TEMPLATE, 
                username=user['username'],
                role=user['role'],
                users=[dict(u) for u in get_db_connection().execute("SELECT * FROM users").fetchall()]
            )
        else:
            error_msg = "Invalid username or password"
            return render_template_string(ERROR_TEMPLATE, error_message=error_msg), 401
    
    except Exception as e:
        # VULNERABLE: Exposing full error messages and stack traces
        error_msg = f"Database Error: {str(e)}"
        return render_template_string(ERROR_TEMPLATE, error_message=error_msg), 500

@app.route('/search', methods=['GET'])
def search():
    """Search users by username"""
    # ===== VULNERABILITY 5: SQL Injection in Search =====
    query_param = request.args.get('query', '')
    
    try:
        conn = get_db_connection()
        c = conn.cursor()
        
        # VULNERABLE: Direct concatenation in search query
        sql_query = f"SELECT * FROM users WHERE username LIKE '%{query_param}%'"
        print(f"[DEBUG] Search query: {sql_query}")  # VULNERABLE: Logging
        
        c.execute(sql_query)
        results = c.fetchall()
        conn.close()
        
        return jsonify([dict(r) for r in results])
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/logout')
def logout():
    """Logout endpoint"""
    return render_template_string(LOGIN_TEMPLATE)

@app.errorhandler(404)
def page_not_found(e):
    """Handle 404 errors"""
    # VULNERABLE: Exposing server information
    error_msg = f"Page not found: {request.path}<br>Server: {request.environ.get('SERVER_SOFTWARE')}"
    return render_template_string(ERROR_TEMPLATE, error_message=error_msg), 404

@app.errorhandler(500)
def internal_error(e):
    """Handle 500 errors"""
    # VULNERABLE: Exposing full traceback
    import traceback
    error_msg = f"Internal Server Error<br><pre>{traceback.format_exc()}</pre>"
    return render_template_string(ERROR_TEMPLATE, error_message=error_msg), 500

# ===== ADDITIONAL VULNERABILITIES SUMMARY =====
"""
Summary of Security Issues in this Application:

1. [CWE-798] Hardcoded Secret Key
   - Impact: Session hijacking, CSRF attacks
   - Location: app.secret_key = 'hardcoded_super_secret_key_12345'

2. [CWE-89] SQL Injection
   - Impact: HIGH - Unauthorized database access, data theft, data manipulation
   - Location: /login and /search endpoints
   - Attack Vector: admin' -- | admin' OR '1'='1

3. [CWE-215] Debug Mode Enabled
   - Impact: Information disclosure, sensitive data exposure
   - Location: app.debug = True

4. [CWE-307] Weak Authentication
   - Impact: Credentials stored in plaintext, no rate limiting
   - Location: Password stored without hashing

5. [CWE-200] Information Exposure Through Error Messages
   - Impact: Revealing system architecture and database structure
   - Location: Exception handlers exposing full error messages

6. [CWE-94] Improper Control of Generation of Code (Logging)
   - Impact: Sensitive query data in logs
   - Location: print statements logging SQL queries
"""

if __name__ == '__main__':
    # VULNERABLE: Debug mode enabled, no SSL/TLS
    print("⚠️  WARNING: This is a vulnerable application for educational purposes only!")
    print("⚠️  DEBUG MODE IS ENABLED - Never enable in production!")
    print("⚠️  Starting vulnerable Flask application on http://127.0.0.1:5000")
    app.run(debug=True, host='127.0.0.1', port=5000)
