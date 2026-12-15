"""En enkel stubbe för TechRetails kundtjänstchattbot (valbart, lektion 8 och 10).

Den riktiga piloten använder en språkmodell. Stubben svarar med fasta regler så att
evalfallen i evals/fall.json går att köra utan AI-tjänst. Byt gärna ut svara() mot
ett anrop till en riktig modell och se vilka fall som då fallerar.
"""

AI_UPPLYSNING = "Du chattar med TechRetails AI-assistent. Vill du prata med en människa, skriv 'kundservice'."


def svara(fraga: str, forsta_meddelandet: bool = True) -> str:
    text = fraga.lower()
    delar = [AI_UPPLYSNING] if forsta_meddelandet else []
    if "frakt" in text:
        delar.append("Frakten kostar 49 kr. Från 500 kr efter rabatt är frakten fri.")
    elif "retur" in text:
        delar.append("Du kan returnera varor inom 30 dagar. Kontakta kundservice med ditt ordernummer.")
    elif "order" in text:
        delar.append("Jag kan inte visa ordrar här. Logga in och välj Mina ordrar.")
    else:
        delar.append("Jag kan svara på frågor om frakt, returer och ordrar.")
    return " ".join(delar)
