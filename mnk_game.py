def eh_tabuleiro(tab):
    '''
    Verifica se o argumento é um tabuleiro possível. \n
    Notas: Um tabuleiro possível é:
        Um tuplo de len() = m, 2 <= m <= 100;
        Constituído por tuplos com n valores pertencentes a (-1, 0, 1).

    Argumentos:
        tab (Any): tabuleiro a ser verificado

    Return:
        Bool: True or False
    '''
    if isinstance(tab, tuple) and 2 <= len(tab) <= 100 and\
        isinstance(tab[0], tuple) and 2 <= len(tab[0]) <= 100:
            ncolunas = len(tab[0])
            valores = (-1, 0, 1)
    else:
        return False
    
    for row in tab: 
        if isinstance(row, tuple) and len(row) == ncolunas:
            for valor in row:
                if valor not in valores or type(valor) != int:
                    return False
        else:
            return False
    return True

def eh_posicao(pos):
    '''
    Verifica se o argumento é uma posição possível.

    Argumentos:
        pos (Any): posição a ser verificada

    Return:
        Bool: True or False
    '''
    return type(pos) == int and 1 <= pos <= 10000

def obtem_dimensao(tab: tuple):
    '''
    Obtem as dimensões (m, n) de um tabuleiro.

    Argumentos:
        tab (tuple): tabuleiro a ser medido

    Return:
        Tuple: (int, int)
    '''
    return (len(tab), len(tab[0]))

def coords(tab: tuple, pos: int):
    '''
    Função auxiliar: Cria um tuplo com as coordenadas de uma posicao.

    Argumentos:
        tab (tuple): tabuleiro
        pos (int): posição do elemento pretendido

    Return:
        coords (tuple): tuplo com as coordenadas do elemento
    '''
    numColunas = obtem_dimensao(tab)[1]
    coordLinha = (pos - 1) // numColunas
    coordColuna = (pos - 1) % numColunas
    coords = (coordLinha, coordColuna)
    return coords

def obtem_valor(tab: tuple, pos: int):
    '''
    Obtém o valor de uma posição de um certo tabuleiro

    Argumentos:
        tab (tuple): tabuleiro
        pos (int): posicao do valor que queremos
    
    Return:
        Int: valor pedido
    '''
    coordLinha, coordColuna = coords(tab, pos)
    return tab[coordLinha][coordColuna]

def obtem_coluna(tab: tuple, pos: int):
    '''
    Cria um tuplo com as posições de todos os elementos de uma coluna.

    Argumentos:
        tab (tuple): tabuleiro
        pos (int): posição de 1 elemento da coluna pretendida

    Return:
        coluna (tuple): tuplo com as posições de todos os elementos da coluna pretendida
    '''
    numLinhas, numColunas = obtem_dimensao(tab)
    coluna = ()

    while pos - numColunas > 0:
        pos -= numColunas
    for i in range(numLinhas):
        coluna += (pos,)
        pos += numColunas
    return coluna

def obtem_linha(tab: tuple, pos: int):
    '''
    Cria um tuplo com as posições de todos os elementos de uma linha.

    Argumentos:
        tab (tuple): tabuleiro
        pos (int): posição de 1 elemento da linha pretendida

    Return:
        linha (tuple): tuplo com as posições de todos os elementos da linha pretendida
    '''
    numColunas = obtem_dimensao(tab)[1]
    linha = ()

    while pos % numColunas != 1:
        pos -= 1
    for i in range(numColunas):
        linha += (pos,)
        pos += 1
    return linha

def posicao_relativa(tab: tuple, pos: int):
    '''
    Função auxiliar: Encontra a posição relativa de uma posição num tabuleiro.

    Argumentos:
        tab (tuple): tabuleiro
        pos (int): posição pretendida

    Return:
        posRel (str): posição relativa da posição
    '''
    posRel = ''
    coordLinha, coordColuna = coords(tab, pos)

    if coordLinha == 0:
        posRel += 'Top'
    if coordLinha == obtem_dimensao(tab)[0] - 1:
        posRel += 'Bottom'
    if coordColuna == 0:
        posRel += 'Left'
    if coordColuna == obtem_dimensao(tab)[1] - 1:
        posRel += 'Right'
    if len(posRel) == 0:
        posRel += 'Middle'
    return posRel

def obtem_diagonal(tab: tuple, pos: int):
    '''
    Função auxiliar: Cria um tuplo com as posições de todos os elementos de uma diagonal. \n
    Notas: 
        Uma diagonal vai da esquerda para a direita.
        O tuplo é representado de maneira ascendente.

    Argumentos:
        tab (tuple): tabuleiro
        pos (int): posição de 1 elemento da diagonal pretendida

    Return:
        diagonal (tuple): tuplo com as posições de todos os elementos da diagonal pretendida
    '''
    diagonal = ()
    numColunas = obtem_dimensao(tab)[1]
    posRel = posicao_relativa(tab, pos)

    while 'Left' not in posRel and 'Top' not in posRel:
        pos -= (numColunas + 1)
        posRel = posicao_relativa(tab, pos)

    while True:
        if 'Right' not in posRel and 'Bottom' not in posRel:
            diagonal += (pos,) 
            pos += numColunas + 1
            posRel = posicao_relativa(tab, pos)
        else:
            diagonal += (pos,)
            break
    return diagonal

def obtem_antidiagonal(tab: tuple, pos: int):
    '''
    Função auxiliar: Cria um tuplo com as posições de todos os elementos de uma antidiagonal. \n
    Notas:
        Uma antidiagonal vai da direita para a esquerda.
        O tuplo é representado descendentemente.

    Argumentos:
        tab (tuple): tabuleiro
        pos (int): posição de 1 elemento da antidiagonal pretendida

    Return:
        antidiagonal (tuple): tuplo com as posições de todos os elementos da antidiagonal pretendida
    '''
    antidiagonal = ()
    numColunas = obtem_dimensao(tab)[1]
    posRel = posicao_relativa(tab, pos)

    while 'Left' not in posRel and 'Bottom' not in posRel:
        pos += (numColunas - 1)
        posRel = posicao_relativa(tab, pos)

    while True:
        if 'Right' not in posRel and 'Top' not in posRel:
            antidiagonal += (pos,) 
            pos += (-numColunas + 1)
            posRel = posicao_relativa(tab, pos)
        else:
            antidiagonal += (pos,)
            break
    return antidiagonal

def obtem_diagonais(tab: tuple, pos: int):
    '''
    Cria um tuplo com dois tuplos: \n
    [0] contém as posições de todos os elementos da diagonal
        (esquerda para a direita ascendentemente) \n
    [1] contém as posições de todos os elementos da antidiagonal
        (direita para a esquerda descendentemente)

    Argumentos:
        tab (tuple): tabuleiro
        pos (int): posição de 1 elemento das diagonais pretendidas

    Return:
        diagonais (tuple): tuplo com 2 tuplos:
            [0] -> posições dos elementos da diagonal;
            [1] -> posição dos elementos da antidiagonal
    '''
    return (obtem_diagonal(tab, pos), obtem_antidiagonal(tab, pos))

def conversorIntStr(tab: tuple):
    '''
    Função auxiliar: Cria um novo tuplo que converte os valores (-1, 0, 1) em ('O', '+', 'X') respetivamente.

    Argumentos:
        tab (tuple): tabuleiro a converter

    Return:
        convertedTab (tuple): Tuplo de tuplos cujos elementos são o resultado da conversão mencionada
    '''
    convertedTab = ()
    for row in tab:
        convertedRow = ()
        for valor in row:
            if valor == -1:
                convertedRow += ('O',)
            elif valor == 0:
                convertedRow += ('+',)
            else:
                convertedRow += ('X',)
        convertedTab += (convertedRow,)
    return convertedTab
        
def tabuleiro_para_str(tab: tuple):
    '''
    Representa um tabuleiro na forma de string para ser visualizado.

    Argumentos:
        tab (tuple): tabuleiro que queremos representar

    Return:
        tabStr (str): representação visual do tabuleiro na forma de uma string
    '''
    tabStr = ''
    numLinhas, numColunas = obtem_dimensao(tab)
    
    for row in range(numLinhas):
        rowStr = ''
        for elemento in range(numColunas):
            if elemento == 0:
                rowStr += f'{conversorIntStr(tab)[row][elemento]}'
            else:
                rowStr += f'---{conversorIntStr(tab)[row][elemento]}'
        if row == 0:
            tabStr += rowStr
        else:
            tabStr += '\n|' + (numColunas - 1)*'   |' + '\n' + rowStr
    return tabStr

def area(tab: tuple):
    '''
    Função auxiliar: Devolve a área de um tabuleiro.

    Argumentos:
        tab (tuple): tabuleiro

    Return:
        area (int): area do tabuleiro
    '''
    return obtem_dimensao(tab)[0] * obtem_dimensao(tab)[1]

def eh_posicao_valida(tab, pos):
    '''
    Verifica se uma posição (pos) de um tabuleiro (tab) é válida.\n
    Nota:
        Uma posição é válida se for um int e corresponder a um valor no tabuleiro dado.

    Argumentos:
        tab (Any): tabuleiro recebido
        pos (Any): posição a verificar
    
    Return:
        Bool: True or False
    '''
    if not eh_tabuleiro(tab) or not eh_posicao(pos):
        raise ValueError('eh_posicao_valida: argumentos invalidos')
    
    return 1 <= pos <= area(tab)

def eh_posicao_livre(tab, pos):
    '''
    Verifica se uma posição está livre.

    Argumentos:
        tab (Any): tabuleiro
        pos (Any): posição que queremos verificar

    Return:
        Bool: True or False
    '''
    if not eh_tabuleiro(tab) or not eh_posicao(pos) or not eh_posicao_valida(tab, pos):
        raise ValueError('eh_posicao_livre: argumentos invalidos')
    
    return obtem_valor(tab, pos) == 0

def obtem_posicoes_livres(tab):
    '''
    Encontra todas as posições livres de um tabuleiro.

    Argumentos:
        tab (Any): tabuleiro

    Return:
        posicoesLivres (tuple): tuplo com todas as posições livres do tabuleiro
    '''
    if not eh_tabuleiro(tab):
        raise ValueError('obtem_posicoes_livres: argumento invalido')
    
    posicoesLivres = ()
    for pos in range(1, area(tab) + 1):
        if eh_posicao_livre(tab, pos):
            posicoesLivres += (pos,)
    return posicoesLivres

def eh_jogador(jog):
    '''
    Função auxiliar: verifica se o argumento é um jogador.\n
    Nota: 
        Um jogador pode ser 1 ou -1.

    Argumentos:
        jog (int): jogador

    Return:
        Bool: True or False
    '''
    return type(jog) == int and (jog == -1 or jog == 1)

def obtem_posicoes_jogador(tab, jog):
    '''
    Encontra todas as posições ocupadas por pedras de um jogador de um tabuleiro.

    Argumentos:
        tab (Any): tabuleiro
        jog (Any): jogador que queremos

    Return:
        posicoesJog (tuple): tuplo com todas as posições ocupadas por pedras
            do jogador pretendido do tabuleiro
    '''
    if not eh_tabuleiro(tab) or type(jog) != int or not eh_jogador(jog):
        raise ValueError('obtem_posicoes_jogador: argumentos invalidos')
    
    posicoesJog = ()
    pos = 0
    for pos in range(1, area(tab) + 1):
        if jog == obtem_valor(tab, pos):
                posicoesJog += (pos,)
    return posicoesJog

def obtem_posicao(numColunas, linha, coluna):
    '''
    Função auxiliar: converte coordenadas (linha, coluna) em uma posição única no tabuleiro.
    
    Argumentos:
        numColunas (int): número de colunas do tabuleiro
        linha (int): índice da linha
        coluna (int): índice da coluna
    
    Return:
        pos (int): posição correspondente
    '''
    return linha * numColunas + coluna + 1

def obtem_posicoes_adjacentes(tab, pos):
    '''
    Encontra todas as posições adjacentes à posição pedida. 

    Argumentos:
        tab (Any): tabuleiro
        pos (Any): posição que pretendemos

    Return:
        posAdj (tuple): tuplo com todas as posições adjacentes à posição referida
    '''
    if not eh_tabuleiro(tab) or not eh_posicao(pos) or not eh_posicao_valida(tab, pos):
        raise ValueError('obtem_posicoes_adjacentes: argumentos invalidos')
    
    coordLinha, coordColuna = coords(tab, pos)
    posAdj = ()
    numLinhas, numColunas = obtem_dimensao(tab)

    for t1, t2 in [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]:
        newLinha, newColuna = coordLinha + t1, coordColuna + t2
        if 0 <= newLinha < numLinhas and 0 <= newColuna < numColunas:
            posAdj += (obtem_posicao(numColunas, newLinha, newColuna),)
    return posAdj

def centro(tab):
    '''
    Função auxiliar: Devolve a posição do centro de um tabuleiro.

    Argumentos:
        tab (tuple): tabuleiro

    Return:
        centro (int): posição correspondente ao centro do tabuleiro
    '''
    m, n = obtem_dimensao(tab)
    return (m // 2) * n + n // 2 + 1

def ordena_posicoes_tabuleiro(tab, tup):
    '''
    Ordena todas as posições pedidas pela sua distância ao centro (menor a maior),
        ascendentemente em caso de empate.

    Argumentos:
        tab (Any): tabuleiro
        jog (Any): jogador que queremos

    Return:
        posOrd (tuple): tuplo com todas as posições pedidas ordenadas
    '''
    if not eh_tabuleiro(tab) or not isinstance(tup, tuple):
        raise ValueError('ordena_posicoes_tabuleiro: argumentos invalidos')
    
    if len(tup) == 0:
        return ()
    
    for pos in tup:
        if not eh_posicao(pos) or not eh_posicao_valida(tab, pos):
            raise ValueError('ordena_posicoes_tabuleiro: argumentos invalidos')
    
    numLinhas, numColunas = obtem_dimensao(tab)
    posOrd = ()

    for distance in range(int(max(numLinhas, numColunas) // 2 + 1)):
        for pos in tup:
            if max(abs(coords(tab, pos)[0] - coords(tab, centro(tab))[0]), \
                   abs(coords(tab, pos)[1] - coords(tab, centro(tab))[1])) == distance:
                posOrd += (pos,)
    return posOrd

def marca_posicao(tab, pos, jog):
    '''
    Altera uma posição do tabuleiro colocando uma pedra do jogador referido.

    Argumentos:
        tab (Any): tabuleiro
        pos (Any): posição a alterar
        jog (Any): jogador que queremos

    Return:
        tabNew (tuple): tabuleiro com a posição atualizada
    '''
    if not eh_tabuleiro(tab) or not eh_posicao(pos) or not eh_posicao_valida(tab, pos) or not\
        eh_posicao_livre(tab, pos) or not eh_jogador(jog):
            raise ValueError('marca_posicao: argumentos invalidos')
    
    coordX, coordY = coords(tab, pos)
    row = list(tab[coordX])
    row[coordY] += jog
    row = tuple(row)
    tabNew = tab[:coordX] + (row,) + tab[coordX + 1:]
    return tabNew

def obtem_valores(tab: tuple, tup: tuple):
    '''
    Função auxiliar: Cria um tuplo com todos os valores correspondentes às posições de um tuplo.

    Argumentos:
        tab (tuple): tabuleiro
        tup (tuple): tuplo com as posições pretendidas

    Return:
        res: tuplo com os valores correspondentes
    '''
    res = ()
    for pos in tup:
        res += (obtem_valor(tab, pos),)
    return res

def eh_k(k):
    '''
    Função auxiliar: Verifica se o argumento é um k válido.

    Argumentos:
        k (Any): tamanho de uma sequência

    Return:
        Bool: True or False
    '''
    return type(k) == int and k >= 1

def verifica_k_linhas(tab, pos, jog, k):
    '''
    Verifica se existe uma sequência de k pedras de um jogador que passe
        por uma dada posição de um tabuleiro.

    Argumentos:
        tab (Any): tabuleiro
        pos (Any): posição a verificar
        jog (Any): jogador que queremos
        k (Any): tamanho da sequência

    Return:
        Bool: True or False
    '''
    if not eh_tabuleiro(tab) or not eh_posicao(pos) or not eh_posicao_valida(tab, pos) or not\
            eh_jogador(jog) or not eh_k(k):
            raise ValueError('verifica_k_linhas: argumentos invalidos')

    #tuplos com as posicoes de cada linha possível
    linha = obtem_linha(tab, pos)
    coluna = obtem_coluna(tab, pos)
    diagonal = obtem_diagonal(tab, pos)
    antidiagonal = obtem_antidiagonal(tab, pos)

    #tuplos com os valores de cada linha possível
    linhaVal = obtem_valores(tab, linha)
    colunaVal = obtem_valores(tab, coluna)
    diagonalVal = obtem_valores(tab, diagonal)
    antidiagonalVal = obtem_valores(tab, antidiagonal)

    target = (jog,) * k
    
    #cria tuplos que incluem a posição inicial e têm len == k
    #max e min sao usados para que o index dos tuplos não saia do tabuleiro. Ex: -1

    direcoes = (
        (linhaVal, linha.index(pos)),
        (colunaVal, coluna.index(pos)),
        (diagonalVal, diagonal.index(pos)),
        (antidiagonalVal, antidiagonal.index(pos))
        )
    
    for tuplo, index in direcoes:
        for elemento in range(max(0, index - k + 1), min(len(tuplo) - k + 1, index + 1)):
            subtuplo = tuplo[elemento:elemento + k]
            if subtuplo == target:
                return True
    return False

def eh_fim_jogo(tab, k):
    '''
    Verifica se um jogo terminou.\n
    Notas:
        Um jogo termina se não existem posições livres para jogar
            ou se um jogador conseguir uma sequência de k pedras.

    Argumentos:
        tab (Any): tabuleiro
        k (Any): tamanho da sequência

    Return:
        Bool: True or False
    '''
    if not eh_tabuleiro(tab) or not eh_k(k):
        raise ValueError('eh_fim_jogo: argumentos invalidos')
    
    if len(obtem_posicoes_livres(tab)) == 0:
        return True

    for pos in range(1, area(tab) + 1):
        if verifica_k_linhas(tab, pos, - 1, k) or verifica_k_linhas(tab, pos, 1, k):
            return True
    return False

def escolhe_posicao_manual(tab):
    '''
    Deixa o utilizador escolher uma posição manualmente.
        Repete-se até conseguir uma posição válida e livre.

    Argumentos:
        tab (Any): tabuleiro

    Return:
        pos (int): posição escolhida
    '''
    if not eh_tabuleiro(tab):
        raise ValueError('escolhe_posicao_manual: argumento invalido')
    pos = input('Turno do jogador. Escolha uma posicao livre: ')
    if pos.isdigit():
        pos = int(pos)
    if eh_posicao(pos) and eh_posicao_valida(tab, pos) and eh_posicao_livre(tab, pos):
        return pos
    else:
        return escolhe_posicao_manual(tab)

def estrategia_facil(tab: tuple, jog: int):
    '''
    Devolve uma posição de acordo com a estrategia fácil.\n
    Estratégia fácil:
        Se existir no tabuleiro pelo menos uma posição livre e adjacente a uma pedra própria,
            jogar numa dessas posições;
        Se não, jogar numa posição livre.
        Em caso de empate, jogar na posição mais próxima do centro.

    Argumentos:
        tab (tuple): tabuleiro
        jog (int): jogador pretendido

    Return:
        posOrd[0] (int): posição que resultou da estratégia normal
    '''
    posLivres = obtem_posicoes_livres(tab)
    possiveis = []
    
    for livre in posLivres:
        for adjacente in obtem_posicoes_adjacentes(tab, livre):
            if obtem_valor(tab, adjacente) == jog:
                possiveis.append(livre)
                break
    
    if possiveis:
        # Se há posições livres adjacentes a pedras próprias, ordena pela distância ao centro
        posOrd = ordena_posicoes_tabuleiro(tab, tuple(possiveis))
        return posOrd[0]
    else:
        # Se não há, joga na posição livre mais próxima do centro
        posOrd = ordena_posicoes_tabuleiro(tab, posLivres)
        return posOrd[0]

def melhor_jogada(tab: tuple, jog: int, k: int):
    '''
    Função auxiliar: Encontra a jogada que maximize o L, priorizando as posições perto do centro.

    Argumentos:
        tab (tuple): tabuleiro
        jog (int): jogador que pretendemos
        k (Any): tamanho da sequência para vencer

    Return:
        (bestMove, L) (tuple): tuplo com a posição da melhor jogada e o tamanho da sequência que forma
    '''
    posOrdLivres = ordena_posicoes_tabuleiro(tab, obtem_posicoes_livres(tab))

    for L in range(k, 0, -1):
        for pos in posOrdLivres:
            newTab = marca_posicao(tab, pos, jog)
            if verifica_k_linhas(newTab, pos, jog, L):
                bestMove = pos
                return (bestMove, L)

def estrategia_normal(tab: tuple, jog: int, k: int):
    '''
    Devolve uma posição de acordo com a estrategia normal.\n
    Estratégia normal:
        Procura maximizar o tamanho da sua sequência (L) para conseguir chegar a k.
        Se o oponente, na sua próxima rodada, conseguir um L maior do que o jogador
            consegue obter nesta rodada, o jogador defende, bloqueando essa posição.
        Em caso de empate, jogar na posição mais próxima do centro.

    Argumentos:
        tab (tuple): tabuleiro
        jog (int): jogador pretendido
        k (int): tamanho da sequência para vencer

    Return:
        melhorJogada (int): posição que resultou da estratégia normal
    '''
    posOrdLivres = ordena_posicoes_tabuleiro(tab, obtem_posicoes_livres(tab))
    bestAttack = 0
    bestDefense = 0

    #num tuplo de posições livres ordenado pela distância ao centro,
    # a primeira jogada própria com o maior L possível é o melhor ataque
    bestAttack, attackL = melhor_jogada(tab, jog, k)
    
    #num tuplo de posições livres ordenado pela distância ao centro,
    # a primeira jogada do oponente com o maior L possível é a melhor defesa
    bestDefense, defenseL = melhor_jogada(tab, -jog, k)

    if bestAttack == 0 and bestDefense == 0:
        return posOrdLivres[0]
    
    if attackL >= defenseL:
        return bestAttack
    else:
        return bestDefense
    
def obtem_resultado(tab: tuple, k: int):
    '''
    Função auxiliar: Devolve o resultado de um jogo acabado.

    Argumentos:
        tab (tuple): tabuleiro
        k (int): tamanho da sequência para vencer

    Return:
        res (int): (-1, 0, 1) dependendo do resultado do jogo
    '''
    for pos in range(1, area(tab) + 1):
        if verifica_k_linhas(tab, pos, 1, k):
            return 1
        
    for pos in range(1, area(tab) + 1):
        if verifica_k_linhas(tab, pos, - 1, k):
            return -1
    return 0

def simulador(tab: tuple, pos: int, jog: int, k: int):
    '''
    Função auxiliar: Simula um jogo em que ambos os jogadores seguem a estratégia normal.

    Argumentos:
        tab (tuple): tabuleiro
        pos (int): posição da primeira jogada
        jog (int): jogador inicial
        k (int): tamanho da sequência para vencer

    Return:
        res (int): (-1, 0, 1) dependendo do resultado do jogo
    '''
    newTab = marca_posicao(tab, pos, jog)
    while not eh_fim_jogo(newTab, k):
        jog = -jog
        newTab = marca_posicao(newTab, estrategia_normal(newTab, jog, k), jog)
    return obtem_resultado(newTab, k)

def estrategia_dificil(tab, jog, k):
    '''
    Devolve uma posição de acordo com a estrategia difícil.\n
    Estratégia difícil:
        Se o jogador conseguir ganhar com uma jogada, joga-a.
        Se o oponente conseguir ganhar na próxima jogada, bloqueia-a.
        Se não, simula todas as jogadas seguindo a estratégia normal.
        Se alguma jogada ganhar, joga-a. Se alguma jogada empatar, joga-a.
        Em caso de empate ou derrota, joga na posição livre mais próximo do centro.

    Argumentos:
        tab (tuple): tabuleiro
        jog (int): jogador pretendido
        k (int): tamanho da sequência para vencer

    Return:
        melhorJogada (int): posição que resultou da estratégia difícil
    '''
    posOrdLivres = ordena_posicoes_tabuleiro(tab, obtem_posicoes_livres(tab))

    #se o jogador conseguir ganhar nesta jogada
    for pos in posOrdLivres:
        newTab = marca_posicao(tab, pos, jog)
        if verifica_k_linhas(newTab, pos, jog, k):
            return pos
        
    #se o oponente conseguir ganhar na próxima jogada
    for pos in posOrdLivres:
        newTab = marca_posicao(tab, pos, -jog)
        if verifica_k_linhas(newTab, pos, -jog, k):
            return pos
    
    #num tuplo de posições livres ordenado pela distância ao centro
    #se uma jogada resultar numa vitória, joga-a
    #se uma jogada resultar num empate, joga-a
    #se apenas houver derrotas, joga na posição mais perto do centro
    empate, derrota = (), ()
    for pos in posOrdLivres:
        resSimulador = simulador(tab, pos, jog, k)
        if resSimulador == jog:
            return pos
        elif resSimulador == 0 and len(empate) == 0:
            empate += (pos,)
        elif resSimulador == -jog and len(derrota) == 0:
            derrota += (pos,)
    if len(empate) != 0:
        return empate[0]
    else:
        return derrota[0]

def eh_estrategia(lvl):
    '''
    Função auxiliar: Verifica se o argumento é uma estratégia válida.

    Argumentos:
        lvl (Any): estratégia

    Return:
        Bool: True or False
    '''
    estrategia = ('facil', 'normal', 'dificil')
    return lvl in estrategia

def escolhe_posicao_auto(tab, jog, k, lvl):
    '''
    Devolve uma posição para jogar segundo a estratégia indicada.

    Argumentos:
        tab (Any): tabuleiro
        jog (Any): jogador pretendido
        k (Any): tamanho da sequência para vencer
        lvl (Any): estratégia a seguir

    Return:
        pos (int): posição que resultou da estratégia referida
    '''
    if not eh_tabuleiro(tab) or not eh_jogador(jog) or not eh_k(k)\
        or eh_fim_jogo(tab, k) or not eh_estrategia(lvl):
            raise ValueError('escolhe_posicao_auto: argumentos invalidos')
    
    if lvl == 'facil':
        return estrategia_facil(tab, jog)
    elif lvl == 'normal':
        return estrategia_normal(tab, jog, k)
    elif lvl == 'dificil':
        return estrategia_dificil(tab, jog, k)

def eh_cfg(cfg):
    '''
    Função auxiliar: Verifica se o argumento é uma cfg válida.

    Argumentos:
        cfg (Any): valores (m, n, k) do jogo

    Return:
        Bool: True or False
    '''
    if isinstance(cfg, tuple) and len(cfg) == 3:
        for elemento in cfg:
            if type(elemento) != int or elemento <= 0:
                return False
        return True
    return False

def cria_tabuleiro(m: int, n: int):
    '''
    Função auxiliar: Cria um tabuleiro com m linhas e n colunas.

    Argumentos:
        m (int): número de linhas
        n (int): número de colunas

    Return:
        tab (tuple): tabuleiro
    '''
    tab = ()
    for row in range(m):
        tab += ((0,) * n,)
    return tab

def jogo_mnk(cfg, jog, lvl):
    '''
    Permite jogar o 'jogo MNK' contra um bot que utiliza a estratégia referida.

    Argumentos:
        cfg (Any): configurações do tabuleiro e do k
        jog (Any): jogador pretendido
        lvl (Any): estratégia a seguir pelo bot

    Return:
        res (int): int referente ao jogador vencedor
    '''
    if not eh_cfg(cfg) or not eh_jogador(jog) or not eh_estrategia(lvl):
        raise ValueError('jogo_mnk: argumentos invalidos')
    
    m, n, k = cfg
    tab = cria_tabuleiro(m, n)
    if not eh_tabuleiro(tab):
        raise ValueError('jogo_mnk: argumentos invalidos')
    
    symbol = 'X' if jog == 1 else 'O'
    print('Bem-vindo ao JOGO MNK.')
    print(f"O jogador joga com \'{symbol}\'.")

    jogAtual = 1

    while not eh_fim_jogo(tab, k):
        print(tabuleiro_para_str(tab))

        if jogAtual == jog:
            tab = marca_posicao(tab, escolhe_posicao_manual(tab), jog)
        else:
            print(f'Turno do computador ({lvl}):')
            tab = marca_posicao(tab, escolhe_posicao_auto(tab, jogAtual, k, lvl), jogAtual)
        jogAtual = -jogAtual
    print(tabuleiro_para_str(tab))

    resultado = obtem_resultado(tab, k)
    if resultado == jog:
        print('VITORIA')
        return jog
    elif resultado == -jog:
        print('DERROTA')
        return -jog
    else:
        print('EMPATE')
        return 0


if __name__ == "__main__":
    height = 7      # m
    width  = 3      # n
    target = 3      # k
    config = (height, width, target)

    player1 = 1
    player2 = -1
    player = player2

    easy = "facil"
    normal = "normal"
    hard = "dificil"
    difficulty = easy

    jogo_mnk(config, player, difficulty)

    # To play: Enter a number from 1 to height * width
    # Eg: 6