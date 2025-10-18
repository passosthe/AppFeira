frutas = {
    'maçã': 1.50,
    'banana': 2.75,
    'uva': 1.90,
    'pera': 1.25,
    'laranja': 0.65,
    'limão': 1.25,
    'goiaba': 2.15,
    'abacaxi': 3.20,
    'jaca': 5.80,
}

soma = 0
while True:

    try:
        fruta_escolhida = input('Qual fruta você deseja? ').lower()
        
        if fruta_escolhida == '' : 
            print('\n---- COMPRA FINALIZADA ----')
            print(f'O valor total da compra é R$ ${soma:.2f}')
            break

        if fruta_escolhida in frutas:
            valor = frutas[fruta_escolhida]
            soma += valor
            print(f'{fruta_escolhida.capitalize()} adicionada. Subtotal: R$ {soma:.2f} reais')
        
        else:
            print(f'ERROR: Não temos a fruta "{fruta_escolhida.capitalize()}". Escolha outra.')
    
    except Exception as e:
        print(f'Ocorreu um erro inesperado: {e}')