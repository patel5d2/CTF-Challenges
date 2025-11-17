from flask import Flask, request, render_template_string, session, redirect, url_for
import sqlite3
import os

app = Flask(__name__)
app.secret_key = 'super_secret_key_12345'

DATABASE = 'database.db'

def init_db():
    with app.app_context():
        db = sqlite3.connect(DATABASE)
        cursor = db.cursor()
        
        # Create users table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY, 
                username TEXT UNIQUE, 
                password TEXT, 
                email TEXT,
                role TEXT DEFAULT 'user',
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Create posts table for additional data
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS posts (
                id INTEGER PRIMARY KEY,
                title TEXT,
                content TEXT,
                author_id INTEGER,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (author_id) REFERENCES users (id)
            )
        """)
        
        # Insert sample data
        users_data = [
            ('admin', 'admin123', 'admin@company.com', 'admin'),
            ('john', 'password123', 'john@company.com', 'user'),
            ('sarah', 'mypassword', 'sarah@company.com', 'user'),
            ('bob', 'secretpass', 'bob@company.com', 'user'),
            ('alice', 'alice123', 'alice@company.com', 'user')
        ]
        
        for username, password, email, role in users_data:
            cursor.execute("""
                INSERT OR IGNORE INTO users (username, password, email, role) 
                VALUES (?, ?, ?, ?)
            """, (username, password, email, role))
        
        # Insert the flag as a special user
        cursor.execute("""
            INSERT OR IGNORE INTO users (username, password, email, role) 
            VALUES ('flag_user', 'flag{sqli_is_fun_and_easy}', 'flag@ctf.com', 'admin')
        """)
        
        # Insert some sample posts
        posts_data = [
            ('Welcome to our Blog', 'This is our first post!', 1),
            ('Security Tips', 'Always use parameterized queries!', 1),
            ('Database Design', 'Proper normalization is key', 2),
            ('Web Development', 'Flask is a great framework', 3)
        ]
        
        for title, content, author_id in posts_data:
            cursor.execute("""
                INSERT OR IGNORE INTO posts (title, content, author_id) 
                VALUES (?, ?, ?)
            """, (title, content, author_id))
        
        db.commit()
        db.close()

@app.route('/')
def index():
    if 'user' in session:
        return redirect(url_for('dashboard'))
    return render_template_string(LOGIN_TEMPLATE)

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username', '')
    password = request.form.get('password', '')
    
    if not username or not password:
        return render_template_string(LOGIN_TEMPLATE, error="Please fill in all fields")
    
    db = sqlite3.connect(DATABASE)
    cursor = db.cursor()
    
    # VULNERABLE: Direct string concatenation - this is the SQL injection point
    query = f"SELECT id, username, email, role FROM users WHERE username = '{username}' AND password = '{password}'"
    
    try:
        cursor.execute(query)
        user = cursor.fetchone()
        db.close()
        
        if user:
            session['user'] = {
                'id': user[0],
                'username': user[1],
                'email': user[2],
                'role': user[3]
            }
            return redirect(url_for('dashboard'))
        else:
            return render_template_string(LOGIN_TEMPLATE, error="Invalid credentials")
    except Exception as e:
        db.close()
        return render_template_string(LOGIN_TEMPLATE, error="Database error occurred")

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('index'))
    
    user = session['user']
    return render_template_string(DASHBOARD_TEMPLATE, user=user)

@app.route('/search')
def search():
    if 'user' not in session:
        return redirect(url_for('index'))
    
    query = request.args.get('q', '')
    results = []
    
    if query:
        db = sqlite3.connect(DATABASE)
        cursor = db.cursor()
        
        # Another vulnerable query for search functionality
        search_query = f"SELECT title, content, username FROM posts p JOIN users u ON p.author_id = u.id WHERE title LIKE '%{query}%' OR content LIKE '%{query}%'"
        
        try:
            cursor.execute(search_query)
            results = cursor.fetchall()
        except Exception as e:
            results = [("Error", f"Search failed: {str(e)}", "System")]
        finally:
            db.close()
    
    return render_template_string(SEARCH_TEMPLATE, query=query, results=results)

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('index'))

# HTML Templates
LOGIN_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Secure Login Portal</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            margin: 0;
            padding: 0;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
        }
        .login-container {
            background: white;
            padding: 2rem;
            border-radius: 10px;
            box-shadow: 0 15px 35px rgba(0, 0, 0, 0.1);
            width: 100%;
            max-width: 400px;
        }
        .login-header {
            text-align: center;
            margin-bottom: 2rem;
        }
        .login-header h1 {
            color: #333;
            margin: 0;
            font-size: 2rem;
        }
        .login-header p {
            color: #666;
            margin: 0.5rem 0 0 0;
        }
        .form-group {
            margin-bottom: 1.5rem;
        }
        .form-group label {
            display: block;
            margin-bottom: 0.5rem;
            color: #555;
            font-weight: 500;
        }
        .form-group input {
            width: 100%;
            padding: 0.75rem;
            border: 2px solid #ddd;
            border-radius: 5px;
            font-size: 1rem;
            transition: border-color 0.3s;
            box-sizing: border-box;
        }
        .form-group input:focus {
            outline: none;
            border-color: #667eea;
        }
        .btn {
            width: 100%;
            padding: 0.75rem;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 5px;
            font-size: 1rem;
            cursor: pointer;
            transition: transform 0.2s;
        }
        .btn:hover {
            transform: translateY(-2px);
        }
        .error {
            background: #fee;
            color: #c33;
            padding: 0.75rem;
            border-radius: 5px;
            margin-bottom: 1rem;
            border: 1px solid #fcc;
        }
        .hint {
            background: #f0f8ff;
            color: #0066cc;
            padding: 0.75rem;
            border-radius: 5px;
            margin-top: 1rem;
            font-size: 0.9rem;
            border: 1px solid #b3d9ff;
        }
    </style>
</head>
<body>
    <div class="login-container">
        <div class="login-header">
            <h1>🔐 Secure Portal</h1>
            <p>Employee Login System</p>
        </div>
        
        {% if error %}
        <div class="error">{{ error }}</div>
        {% endif %}
        
        <form method="POST" action="/login">
            <div class="form-group">
                <label for="username">Username:</label>
                <input type="text" id="username" name="username" required>
            </div>
            <div class="form-group">
                <label for="password">Password:</label>
                <input type="password" id="password" name="password" required>
            </div>
            <button type="submit" class="btn">Login</button>
        </form>
        
        <div class="hint">
            💡 <strong>Hint:</strong> Try common usernames like 'admin', 'john', 'sarah'. 
            The system might have some interesting behavior with special characters...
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
    <title>Dashboard - Secure Portal</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: #f5f5f5;
            margin: 0;
            padding: 0;
        }
        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 1rem 2rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .header h1 {
            margin: 0;
        }
        .user-info {
            display: flex;
            align-items: center;
            gap: 1rem;
        }
        .logout-btn {
            background: rgba(255, 255, 255, 0.2);
            color: white;
            border: 1px solid rgba(255, 255, 255, 0.3);
            padding: 0.5rem 1rem;
            border-radius: 5px;
            text-decoration: none;
            transition: background 0.3s;
        }
        .logout-btn:hover {
            background: rgba(255, 255, 255, 0.3);
        }
        .container {
            max-width: 1200px;
            margin: 2rem auto;
            padding: 0 2rem;
        }
        .welcome-card {
            background: white;
            padding: 2rem;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
            margin-bottom: 2rem;
        }
        .features {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 1.5rem;
        }
        .feature-card {
            background: white;
            padding: 1.5rem;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
        }
        .feature-card h3 {
            color: #333;
            margin-top: 0;
        }
        .search-form {
            display: flex;
            gap: 0.5rem;
            margin-top: 1rem;
        }
        .search-form input {
            flex: 1;
            padding: 0.5rem;
            border: 2px solid #ddd;
            border-radius: 5px;
        }
        .search-form button {
            padding: 0.5rem 1rem;
            background: #667eea;
            color: white;
            border: none;
            border-radius: 5px;
            cursor: pointer;
        }
        .role-badge {
            background: #667eea;
            color: white;
            padding: 0.25rem 0.5rem;
            border-radius: 3px;
            font-size: 0.8rem;
            text-transform: uppercase;
        }
    </style>
</head>
<body>
    <div class="header">
        <h1>🏢 Company Portal</h1>
        <div class="user-info">
            <span>Welcome, {{ user.username }}!</span>
            <span class="role-badge">{{ user.role }}</span>
            <a href="/logout" class="logout-btn">Logout</a>
        </div>
    </div>
    
    <div class="container">
        <div class="welcome-card">
            <h2>Welcome to your dashboard!</h2>
            <p>You are logged in as <strong>{{ user.username }}</strong> ({{ user.email }}) with <strong>{{ user.role }}</strong> privileges.</p>
        </div>
        
        <div class="features">
            <div class="feature-card">
                <h3>🔍 Search Posts</h3>
                <p>Search through company blog posts and announcements.</p>
                <form method="GET" action="/search" class="search-form">
                    <input type="text" name="q" placeholder="Search posts..." required>
                    <button type="submit">Search</button>
                </form>
            </div>
            
            <div class="feature-card">
                <h3>📊 User Management</h3>
                <p>Manage user accounts and permissions.</p>
                <p><em>Admin access required</em></p>
            </div>
            
            <div class="feature-card">
                <h3>📈 Analytics</h3>
                <p>View system usage statistics and reports.</p>
                <p><em>Coming soon...</em></p>
            </div>
        </div>
    </div>
</body>
</html>
'''

SEARCH_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Search Results - Secure Portal</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: #f5f5f5;
            margin: 0;
            padding: 0;
        }
        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 1rem 2rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .header h1 {
            margin: 0;
        }
        .nav-links a {
            color: white;
            text-decoration: none;
            margin-left: 1rem;
        }
        .container {
            max-width: 1200px;
            margin: 2rem auto;
            padding: 0 2rem;
        }
        .search-card {
            background: white;
            padding: 2rem;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
            margin-bottom: 2rem;
        }
        .search-form {
            display: flex;
            gap: 0.5rem;
        }
        .search-form input {
            flex: 1;
            padding: 0.75rem;
            border: 2px solid #ddd;
            border-radius: 5px;
            font-size: 1rem;
        }
        .search-form button {
            padding: 0.75rem 1.5rem;
            background: #667eea;
            color: white;
            border: none;
            border-radius: 5px;
            cursor: pointer;
        }
        .results {
            background: white;
            border-radius: 10px;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
            overflow: hidden;
        }
        .result-item {
            padding: 1.5rem;
            border-bottom: 1px solid #eee;
        }
        .result-item:last-child {
            border-bottom: none;
        }
        .result-title {
            font-size: 1.2rem;
            font-weight: bold;
            color: #333;
            margin-bottom: 0.5rem;
        }
        .result-content {
            color: #666;
            margin-bottom: 0.5rem;
        }
        .result-author {
            color: #999;
            font-size: 0.9rem;
        }
        .no-results {
            text-align: center;
            padding: 2rem;
            color: #666;
        }
    </style>
</head>
<body>
    <div class="header">
        <h1>🔍 Search Results</h1>
        <div class="nav-links">
            <a href="/dashboard">Dashboard</a>
            <a href="/logout">Logout</a>
        </div>
    </div>
    
    <div class="container">
        <div class="search-card">
            <form method="GET" action="/search" class="search-form">
                <input type="text" name="q" value="{{ query }}" placeholder="Search posts..." required>
                <button type="submit">Search</button>
            </form>
        </div>
        
        {% if query %}
        <div class="results">
            {% if results %}
                {% for title, content, author in results %}
                <div class="result-item">
                    <div class="result-title">{{ title }}</div>
                    <div class="result-content">{{ content }}</div>
                    <div class="result-author">By: {{ author }}</div>
                </div>
                {% endfor %}
            {% else %}
                <div class="no-results">
                    <h3>No results found</h3>
                    <p>Try different search terms or check your spelling.</p>
                </div>
            {% endif %}
        </div>
        {% endif %}
    </div>
</body>
</html>
'''

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=8080, debug=True)