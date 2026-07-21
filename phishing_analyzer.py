# ==============================
# Phishing Analyzer Tool
# DecodeLabs Internship Project
# Author: Muhammad Asad Anwar
# ==============================

# Suspicious keywords
SUSPICIOUS_KEYWORDS = [
    "urgent",
    "verify",
    "password",
    "reset",
    "login",
    "click here",
    "immediately",
    "account suspended",
    "bank",
    "otp",
    "confirm",
    "update"
]

# Dangerous attachment extensions
DANGEROUS_EXTENSIONS = [
    ".exe",
    ".bat",
    ".cmd",
    ".scr",
    ".js",
    ".vbs",
    ".msi"
]

# Suspicious domains
SUSPICIOUS_DOMAINS = [
    ".xyz",
    ".top",
    ".ru",
    ".tk",
    ".click",
    ".shop"
]


def check_sender(sender):
    sender = sender.lower()

    for domain in SUSPICIOUS_DOMAINS:
        if domain in sender:
            return True

    return False


def check_subject(subject):
    subject = subject.lower()

    for keyword in SUSPICIOUS_KEYWORDS:
        if keyword in subject:
            return True

    return False


def check_body(body):
    body = body.lower()

    for keyword in SUSPICIOUS_KEYWORDS:
        if keyword in body:
            return True

    return False


def check_link(link):
    link = link.lower()

    if link.startswith("http://"):
        return True

    for domain in SUSPICIOUS_DOMAINS:
        if domain in link:
            return True

    return False


def check_attachment(filename):
    filename = filename.lower()

    for extension in DANGEROUS_EXTENSIONS:
        if filename.endswith(extension):
            return True

    return False


def analyze_email(sender, subject, body, link, attachment):

    risk_score = 0
    reasons = []

    if check_sender(sender):
        risk_score += 1
        reasons.append("Suspicious sender domain")

    if check_subject(subject):
        risk_score += 1
        reasons.append("Suspicious subject")

    if check_body(body):
        risk_score += 1
        reasons.append("Suspicious email content")

    if check_link(link):
        risk_score += 1
        reasons.append("Suspicious link")

    if check_attachment(attachment):
        risk_score += 1
        reasons.append("Dangerous attachment")

    if risk_score == 0:
        status = "SAFE"

    elif risk_score <= 2:
        status = "SUSPICIOUS"

    else:
        status = "MALICIOUS"

    return status, risk_score, reasons

def main():

    print("=" * 50)
    print("      PHISHING ANALYZER TOOL")
    print("=" * 50)

    sender = input("Enter Sender Email: ")
    subject = input("Enter Subject: ")
    body = input("Enter Email Body: ")
    link = input("Enter Link (Leave blank if none): ")
    attachment = input("Enter Attachment (Leave blank if none): ")

    status, risk_score, reasons = analyze_email(
        sender,
        subject,
        body,
        link,
        attachment
    )

    print("\n" + "=" * 50)
    print("ANALYSIS RESULT")
    print("=" * 50)

    print(f"Risk Score : {risk_score}")
    print(f"Status     : {status}")

    if reasons:
        print("\nReasons:")
        for reason in reasons:
            print(f"- {reason}")
    else:
        print("\nNo suspicious indicators found.")

    print("\nRecommendation:")

    if status == "SAFE":
        print("The email appears to be safe.")

    elif status == "SUSPICIOUS":
        print("Be careful. Verify the sender before taking any action.")

    else:
        print("Do NOT click any links or open attachments.")
        print("Report the email immediately.")

    print("=" * 50)


if __name__ == "__main__":
    try:
        main()

    except KeyboardInterrupt:
        print("\n\nProgram cancelled by user.")

    except Exception as error:
        print("\nAn unexpected error occurred.")
        print(error)