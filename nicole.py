
'''
   Como lavar o cabelo

primeiro passo: Pegue o frasco do shampoo 

segundo passo: Espalhe nas duas mãos

terceiro passo: Quando fizar espuma, passe o shampoo da suas mãos no cabelo (não passe no cumprimento para não ressecar o cumprimento do cabelo, pois quando enxaguar o cabelo com a água já vai lavar com o shampoo)

quarto passo: Quando o seu cabelo fizer espuma enxague com água

quinto passo: Se o seu cabelo não tiver feito espuma na lavagem anterior lave novamente repetindo os passos

sexto passo: Após a lavagem com o shampoo pegue o frasco de condicionador

décimo passo: Coloque o condicionador na sua mão e espalhe novamente em uma mão para a outra 

décimo primeiro passo: Depois de espalhar o condicionador na suas mãos espalhe no cumprimento do cabelo (não passe na raiz para não deixar ela oleosa)

décimo segundo passo: Depois de 5 minutos agindo o condicionador enxague com água 

décimo terceiro passo: Após o enxague você precisa secar o cabelo com uma toalha sem esfregar, de apenas leves apertos com a toalha para tirar o excesso de água

        CABELO FINALIZADO
'''

def como_lavar_o_cabelo(cabelo_tipos):
    print('Lavando o cabel-Sistema simples')
    print('Instruções para lavar o cabelo')
    print('1. Pegue o frasco do shampoo e espalhe nas duas mãos')
    print('2. Quando fizar espuma, passe o shampoo da suas mãos no cabelo (não passe no cumprimento para não ressecar o cumprimento do cabelo, pois quando enxaguar o cabelo com a água já vai lavar com o shampoo)')
    print('3. Quando o seu cabelo fizer espuma enxague com água')
    print('4. Se o seu cabelo não tiver feito espuma na lavagem anterior lave novamente repetindo os passos')
    print('5. Após a lavagem com o shampoo pegue o frasco de condicionador')
    print('6. Coloque o condicionador na sua mão e espalhe novamente em uma mão para a outra')
    print('7. Depois de espalhar o condicionador na suas mãos espalhe no cumprimento do cabelo (não passe na raiz para não deixar ela oleosa)')
    print('8. Depois de 5 minutos agindo o condicionador enxague com água ')
    print('9. Após o enxague você precisa secar o cabelo com uma toalha sem esfregar, de apenas leves apertos com a toalha para tirar o excesso de água')

    if cabelo_tipos() == 'limpo':
        resultado = 'Cabelo recém lavado, hidratado e com bom cheiro'
    elif cabelo_tipos() == 'medio':
        resultado = 'Cabelo lavado no dia anterior'
    else:
        resultado = 'Cabelo não lavado e sujo !'

        return resultado
    
    lavar_ou_não = input("Você vai falar o cabelo ou não?")