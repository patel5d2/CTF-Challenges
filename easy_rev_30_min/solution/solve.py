import subprocess

password = "password123"

process = subprocess.Popen(['/Users/dharminpatel/CTF/easy_rev_30_min/challenge/binary'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

output, error = process.communicate(input=password)

print(output)
