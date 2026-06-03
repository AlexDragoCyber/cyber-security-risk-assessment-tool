# Cyber Security Risk Assessment Tool
# This program calculates cyber risk levels using likelihood and impact
# and suggests basic security controls.

print("Cyber Security Risk Assessment Tool")
print("Rate likelihood and impact from 1 to 5.\n")

risk_register = []

# Function to get a valid score from 1 to 5
def get_score(question):
    while True:
        try:
            score = int(input(question))
            if score >= 1 and score <= 5:
                return score
            else:
                print("Please enter a number between 1 and 5.")
        except ValueError:
            print("Invalid input. Please enter a number only.")

# Function to decide risk level
def get_risk_level(risk_score):
    if risk_score <= 5:
        return "Low"
    elif risk_score <= 12:
        return "Medium"
    else:
        return "High"

# Function to suggest control
def get_control(threat_name):
    threat_lower = threat_name.lower()

    if "ransomware" in threat_lower:
        return "Use regular backups, antivirus protection, patching and staff awareness training."
    elif "phishing" in threat_lower:
        return "Use email filtering, multi-factor authentication and phishing awareness training."
    elif "password" in threat_lower:
        return "Use a strong password policy, multi-factor authentication and password manager guidance."
    elif "malware" in threat_lower:
        return "Use antivirus protection, software updates and safe download policies."
    elif "insider" in threat_lower:
        return "Use access control, monitoring, staff policies and least privilege permissions."
    elif "data breach" in threat_lower:
        return "Use encryption, access control, monitoring and secure data handling procedures."
    else:
        return "Review the threat and apply suitable security controls based on likelihood and impact."

while True:
    threat_name = input("\nEnter the cyber threat name: ").strip()

    likelihood = get_score("Enter likelihood score (1-5): ")
    impact = get_score("Enter impact score (1-5): ")

    risk_score = likelihood * impact
    risk_level = get_risk_level(risk_score)
    control = get_control(threat_name)

    risk = {
        "Threat": threat_name,
        "Likelihood": likelihood,
        "Impact": impact,
        "Risk Score": risk_score,
        "Risk Level": risk_level,
        "Recommended Control": control
    }

    risk_register.append(risk)

    another = input("\nDo you want to add another risk? yes/no: ").strip().lower()

    if another != "yes":
        break

print("\nCyber Security Risk Register")
print("-" * 40)

for risk in risk_register:
    print("\nThreat:", risk["Threat"])
    print("Likelihood:", risk["Likelihood"])
    print("Impact:", risk["Impact"])
    print("Risk score:", risk["Risk Score"])
    print("Risk level:", risk["Risk Level"])
    print("Recommended control:", risk["Recommended Control"])

print("\nRisk assessment completed.")