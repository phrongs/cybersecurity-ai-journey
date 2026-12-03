def main():
    ip, incident, severity = incident_rep()
    print("--- Security Incident Report ---")
    print("IP address:", ip)
    print("Incident type:", incident)
    print("Severity of incident:", severity)

def incident_rep():
    ip = input("Enter IP address: ")
    incident = input("Enter incident type: ")
    severity = input("Enter severity of incident: ")
    return ip, incident, severity

main()
