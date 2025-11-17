# Challenge: Medium Web SQLi

**Category:** Web
**Difficulty:** Medium
**Points:** 300
**Author:** Dharmin Patel

## Description
I made a secure login portal. I bet you can't get in!

## Files Provided
- `challenge/` - The web application source code and Dockerfile.

## Instructions
To run the challenge:

1. `cd challenge`
2. `docker build -t medium_web_sqli .`
3. `docker run -p 5000:5000 medium_web_sqli`

The application will be available at `http://localhost:5000`.

## Flag Format
`flag{...}`

## Tags
#web #sqli #medium
