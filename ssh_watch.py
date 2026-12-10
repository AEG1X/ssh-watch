existAccount = 0
invalidAccount = 0
connectionAccept = 0

with open("ssh.log", "r", encoding="utf-8") as f:
    for ligne in f:
        if "Invalid user" in ligne:
            invalidAccount += 1
        if "Accepted publickey" in ligne:
            connectionAccept += 1
        if "authenticating user" in ligne:
            existAccount += 1

print(f"Tentatives de connexions sur des comptes existants: {existAccount}")
print(f"Tentatives de connexions sur des comptes inexistants : {invalidAccount}")
print(f"Connexions réussies : {connectionAccept}")