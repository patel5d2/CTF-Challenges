# Challenge: Medium Web SQLi

**Category:** Web
**Difficulty:** Medium
**Points:** 300
**Author:** Dharmin Patel

## Description
I made a secure login portal. I bet you can't get in!

## Files Provided
- `challenge/` - The web application source code and Dockerfile.

## How to Run

1.  Navigate to the `challenge` directory.
2.  Build the Docker image: `docker build -t medium_web_sqli .`
3.  Run the Docker container: `docker run -p 8080:8080 medium_web_sqli`

The application will be available at `http://localhost:8080`.

## Context7 Help

If you need help with the technologies used in this challenge, you can ask your AI assistant:

- `use context7 to explain Docker`
- `use context7 to explain Flask`
- `use context7 to explain SQL injection`

## Flag Format
`flag{...}`

## Tags
#web #sqli #medium
