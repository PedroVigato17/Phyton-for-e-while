nome = input("Digite seu nome: ")
sair = int(input("Digite 1 para continuar e 0 para parar: "))
pontos = 0
rodadas = 0


while sair != 0:
    print("Qual é a cor do céu? (AZUL, ROSA, ROXO) ") 
    cor =str(input())
    if cor == "AZUL":
        print("Você está correto!")
        pontos +1
        print("Proxima prgunta!")
        
    else:
        print("Você errou mas não se abale! A resposta era AZUL ")
        print("Proxima prgunta!")
        
    print("Qual é a seleção penta campeã?(BRASIL, ARGENTINA, ITALIA) ")
    seleção = str(input())
    if seleção == "BRASIL":
        print("Você está correto!")
        pontos +1
        print("Proxima prgunta!")
    else:
        print("Você errou mas não se abale! A resposta era BRASIL ")
        print("Proxima prgunta!")
    print("Qual o camisa 10 da seleção? (NEYMAR, VINI JR, ENDRICK)")
    jogador = input()
    if jogador == "NEYMAR":
        print("Você está correto!")
        pontos +1
        print("Proxima prgunta!")
    else:
        print("Você errou mas não se abale! A resposta era NEYMAR ")
        print("Proxima prgunta!")
    print("Contra quem foi o primeiro jogo do Brasil? (ESCOCIA, HAITI, MARROCOS) ")
    oponente = input()
    if oponente == "MARROCOS":
        print("Você está correto!")
        pontos +1
        print("Proxima prgunta!")
    else:
        print("Você errou mas não se abale! A resposta era MARROCOS ")
        print("Proxima prgunta!")
    print("Qual jogador só fica no banco? (VINI JR, RAPHINHA, ENDRICK)")
    banco = input()
    if banco == "ENDRICK":
        print("Você está correto!")
        pontos +1
        print("Proxima prgunta!")
    else:
        print("Você errou mas não se abale! A resposta era ENDRICK ")
        print("Proxima prgunta!")
    print("Você acabou o jogo com", pontos, "pontos")
    print("")
    print("Se quiser tentar novamente 1, se não digite 0")
    rodadas +1
    sair
    validacao_de_partida = input("Você quer jogar novamente ? ").lower()
    if validacao_de_partida != "sim" :
        rodadas +1
        break    
    

    



