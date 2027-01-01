from fpdf import FPDF
from datetime import datetime

wifi_security_rules = {
    "WPA3":{
        "level":"Recommended",
        "explanation":"WPA3 is the newest and most robust protocol on the list. It provides better protection against password-guessing attempts and uses modern encryption.",
        "recommendations":["Maintain this setting and ensure the password is strong."]
    },
    "WPA2":{
        "level":"Acceptable",
        "explanation":"WPA2 is still widely used and considered secure when configured with AES encryption. However, it is older than WPA3 and lacks its latest security protections.",
        "recommendations":[
            "Use WPA2 with AES encryption and a strong password.",
            "Upgrade to WPA3 as soon as devices are compatible."
        ]
    },
    "WEP":{
        "level":"Weak",
        "explanation":"WEP is an obsolete protocol whose key can be cracked in just a few minutes.",
        "recommendations":[
            "Disable WEP immediately.",
            "Upgrade to at least WPA2-AES or WPA3."
        ]
    },
    "OPEN":{
        "level":"Critical",
        "explanation":"No authentication or encryption: all traffic is transmitted in plaintext.",
        "recommendations":[
            "Avoid using this network without a VPN.",
            "Enable WPA2-AES at minimum (ideally WPA3)."
        ]
    }
}

def security_analysis():
    """Prompts the user for a Wi-Fi protocol and returns its security details."""
    while True:
        wifi_security_type = input("Enter a Wi-Fi security type (WPA3, WPA2, WEP, Open): ").replace(" ","").upper()
        if wifi_security_type in wifi_security_rules:
            return wifi_security_type, wifi_security_rules[wifi_security_type]
        else:
            print("Unknown Wi-Fi security type. This security type is not covered in this analysis.")
            print("Try again. Enter a valid type!\n")

def display_analysis_report(wifi_security_type, infos):
    """Displays the Wi-Fi security analysis report in the terminal"""
    print("\n" + "=" * 40)
    print("         Security Analysis Report")
    print("=" * 40)

    print(f"Selected Wi-Fi type: {wifi_security_type}")
    print(f"Security level: {infos['level']}")
    print(f"\nExplanation: {infos['explanation']}")
    print("\nRecommendations:")
    for rec in infos["recommendations"]:
        print(f" -{rec}")

def generate_pdf_analysis_report(wifi_security_type,infos):
    """Generates a color-coded PDF report for the selected Wi-Fi protocol."""
    #Pdf creation
    pdf = FPDF()
    pdf.add_page()

    #Report title
    pdf.set_font("Helvetica", style="B", size=16)
    pdf.cell(
        w=0,
        h=10,
        text="WI-FI SECURITY ANALYSIS REPORT",
        border=1,
        align="C",
        new_x="LMARGIN",
        new_y="NEXT",
    )
    pdf.ln(10)

    #Wi-fi type and security level
    pdf.set_font("Helvetica", style="B", size=12)
    pdf.cell(
        w=0,
        h=8,
        text=f"Selected wi-fi type: {wifi_security_type}",
        new_x="LMARGIN",
        new_y= "NEXT"
    )

    pdf.cell(w=33, h=8, text=f"Security level:", new_x="END", new_y="TOP")
    level = infos["level"].lower()
    if "critical" in level:
        pdf.set_text_color(220, 0, 0) #red
    elif "weak" in level:
        pdf.set_text_color(255, 140, 0) #orange
    elif "acceptable" in level:
        pdf.set_text_color(204, 153, 0) #yellow
    elif "recommended" in level:
        pdf.set_text_color(0, 150, 0) #green
    pdf.cell(w=0, h=8, text=level.upper(), new_x="LMARGIN", new_y="NEXT")
    pdf.set_text_color(0,0,0)
    pdf.ln(5)

    #Explanation section
    pdf.set_font("Helvetica", style="B", size=12)
    pdf.cell(
        w=0,
        h=8,
        text="Explanation:",
        new_x="LMARGIN",
        new_y="NEXT"
    )

    pdf.set_font("Helvetica", size=11)
    pdf.multi_cell(w=0, h=7, text=infos["explanation"], new_x="LMARGIN", new_y="NEXT")
    pdf.ln(5)

    #Recommandation section
    pdf.set_font("Helvetica", style="B", size=12)
    pdf.cell(w=0, h=8, text="Recommendations:", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", size=11)
    for rec in infos["recommendations"]:
        pdf.multi_cell(w=0, h=7, text=f"- {rec}", new_x="LMARGIN", new_y="NEXT")

    #file storage with date and time
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filename= f"Wifi_Security_Report_{wifi_security_type}_{timestamp}.pdf"
    pdf.output(filename)
    print(f"PDF report successfully generated: {filename}")


#main program
if __name__ == "__main__":

    wifi_security_type, infos = security_analysis()
    display_analysis_report(wifi_security_type,infos)
    while True:
        choice = input("\nDo you want to generate a PDF report? (yes/no): ").replace(" ","").lower()
        if choice in ["yes","y"]:
            generate_pdf_analysis_report(wifi_security_type, infos)
            break
        elif choice in ["no","n"]:
            print("PDF generation skipped. Goodbye!")
            break
        else:
            print("Invalid input. Please enter 'yes' or 'no'.")














