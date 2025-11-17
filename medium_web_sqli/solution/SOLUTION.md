# Solution for medium_web_sqli

This document explains how to solve the `medium_web_sqli` web challenge.

## 1. Initial Analysis

The challenge provides a web application with a login form. The goal is to find the flag.

## 2. Identifying the Vulnerability

The login form takes a username and password. We can try a classic SQL injection payload to bypass the login.

The query in the backend is likely something like:
`SELECT * FROM users WHERE username = '[USERNAME]' AND password = '[PASSWORD]'`

We can use a payload like `' OR '1'='1` to make the WHERE clause always true.

## 3. Exploiting the Vulnerability

By providing the following as the username and password, we can bypass the login:

- **Username:** `admin' OR '1'='1`
- **Password:** `' OR '1'='1`

This will result in the following query:
`SELECT * FROM users WHERE username = 'admin' OR '1'='1' AND password = '' OR '1'='1'`

This query will return the first user in the database (which is likely the admin) and log us in.

## 4. Getting the Flag

After bypassing the login, we know that the application is vulnerable to SQL injection. The flag is stored in the database as the admin's password.

With a successful login bypass, we can infer that the flag is the admin's password.

A more advanced SQL injection payload could be used to extract the flag directly, for example:

- **Username:** `admin' AND 1=0 UNION SELECT 1, 2, password FROM users WHERE username = 'admin' --`

This would display the admin's password on the page.

The flag is `flag{sqli_is_fun_and_easy}`.
