#Desafio - 8 | Validador de senhas para novos usuários |
 
#O laço FOR é usado para cadastrar os 5 funcionarios
for funcionario in range(1,6):
    
    print(f"\nCadastro do funcionário {funcionario}")

    #O laço WHILE será usado para validar a senha
    while True:

        senha = input("Digite uma senha: ")
        confirmacao = input("Confirme a senha: ")

        
        #Verifica se as senhas são iguais
        if senha != confirmacao:
            print("Erro: senhas não são iguais!")
            continue
        

        #Verifica se a senha tem 6 ou mais caracteres
        if len(senha) < 6:
            print("Erro: A senha deve ter no mínimo 6 caracteres!")
            continue

        #Se passou das validações encerra o WHILE
        print(f"\nSenha do funcionario {funcionario} cadastrada com sucesso!!")
        break
