# SQL Injection Challenge

## Overview
This is a medium-difficulty SQL injection challenge that simulates a realistic web application with multiple vulnerabilities.

## Features
- **Modern UI**: Professional-looking login portal with responsive design
- **Session Management**: Proper user sessions and authentication flow
- **Multiple Vulnerabilities**: Both login and search functionality are vulnerable
- **Realistic Data**: Sample users, blog posts, and database structure
- **Educational**: Demonstrates real-world SQL injection scenarios

## Vulnerabilities
1. **Login SQL Injection**: Direct string concatenation in login query
2. **Search SQL Injection**: Vulnerable search functionality
3. **Error Disclosure**: Database errors are shown to users

## Challenge Structure
- **Login System**: Username/password authentication
- **Dashboard**: User dashboard after successful login
- **Search**: Blog post search functionality
- **Database**: SQLite database with users and posts tables

## Flag Location
The flag is stored as the password for a special user account named `flag_user`.

## Exploitation
Players can exploit the SQL injection vulnerabilities to:
1. Bypass authentication using payloads like `admin' OR '1'='1' --`
2. Extract the flag using UNION-based injection
3. Access the flag user account directly

## Deployment
```bash
# Build and run with Docker
docker build -t sql-injection-challenge .
docker run -p 5000:5000 sql-injection-challenge

# Or run directly with Python
python3 app.py
```

## Testing
Use the included `test_sqli.py` script to verify the vulnerabilities work correctly.

## Educational Value
This challenge teaches:
- SQL injection attack vectors
- Authentication bypass techniques
- Database error handling
- Input validation importance
- Real-world web application security

