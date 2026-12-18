contador_validos = 0
contador_invalidos = 0
while True:
    ip = input("Digite o IP: ").strip()
    if ip == "sair":
        break
    partes = ip.split(".")
    qtd = len(partes)
    if qtd != 4:
        print(f"Inválido: tem {qtd} partes, precisa de 4")
        valido = False
    else:
        valido = True 
        for parte in partes:
            if not parte.isdigit():
                print(f"Inválido: {parte!r}, não é número")
                valido = False 
                break
            elif int(parte) > 255:
                print(f"Inválido: {int(parte)}, passa de 255")
                valido = False
                break
        if valido:
            primeiro = int(partes[0])
            segundo = int(partes[1])

            if primeiro == 127:
                print(f"{ip} é loopback")
            elif primeiro == 172 and 16 <= segundo <= 31: 
                print(f"{ip} é privado")
            elif primeiro == 192 and segundo == 168: 
                print(f"{ip} é privado")
            elif primeiro == 10:
                print(f"{ip} é privado")
            else:
                print(f"{ip} é público")
    if valido:
        contador_validos += 1
    else:
        contador_invalidos += 1
print(f"Válidos: {contador_validos} | Inválidos: {contador_invalidos}")


        

        



 