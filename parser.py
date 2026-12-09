ligne = "Dec 9 10:12:01 srv sshd[1234]: Failed password for root from 203.0.113.5 port 52144 ssh2"
print(ligne)

split_ligne = ligne.split()

if "from" in split_ligne:
    position_from = split_ligne.index("from")
    user = split_ligne[position_from - 1]
    ip = split_ligne[position_from + 1]
    print(user, ip)

if "Failed" in split_ligne:
    print("Failed login attempt detected.")
elif "Accepted" in split_ligne:
    print("Successful login attempt detected.")
