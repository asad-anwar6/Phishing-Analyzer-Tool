# Phishing Analyzer Tool

A Python-based phishing analysis tool developed for the DecodeLabs Internship Program. This project analyzes an email based on multiple phishing indicators and classifies it as Safe, Suspicious, or Malicious.

## Features

- Analyze sender email address
- Detect suspicious subject keywords
- Analyze email body content
- Check suspicious links
- Detect dangerous file attachments
- Calculate risk score
- Classify emails as Safe, Suspicious, or Malicious
- Display reasons for the detected risk
- Provide security recommendations

## How It Works

The program asks the user to enter:

- Sender Email
- Subject
- Email Body
- Link
- Attachment

The email is analyzed using multiple phishing indicators. Each detected red flag increases the risk score.

Finally, the program displays:

- Risk Score
- Email Status
- Reasons
- Recommendation

## Technologies Used

- Python
- Functions
- Lists
- Loops
- Conditional Statements
- String Methods
- Exception Handling

## How to Run

1. Download or clone the repository.
2. Open the project folder.
3. Run the following command:

`python phishing_analyzer.py`

## Project Structure

Phishing-Analyzer-Tool/

├── phishing_analyzer.py

├── README.md

└── .gitignore

## Example

Input

Sender: support@bank.xyz

Subject: Urgent Password Reset

Body: Click here to verify your account immediately.

Link: http://bank-login.xyz

Attachment: invoice.exe

Output

Risk Score: 5

Status: MALICIOUS

Reasons:

- Suspicious sender domain
- Suspicious subject
- Suspicious email content
- Suspicious link
- Dangerous attachment

Recommendation:

Do NOT click links or open attachments.
Report the email immediately.

## Author

Muhammad Asad Anwar