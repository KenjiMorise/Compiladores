import PySimpleGUI as sg

# ------------ Analisador Léxico ----------------------

# definição da função transição: um dicionário dentro de outro dicionário
# ----------------------- função de transição ------------------------

transicao = {
    'q0': {'a': 'qf1',
           'b': 'qf1',
           'c': 'qf1',
           'd': 'qf1',
           'e': 'qf1',
           'f': 'qf1',
           'g': 'qf1',
           'h': 'qf1',
           'i': 'qf1',
           'j': 'qf1',
           'k': 'qf1',
           'l': 'qf1',
           'm': 'qf1',
           'n': 'qf1',
           'o': 'qf1',
           'p': 'qf1',
           'q': 'qf1',
           'r': 'qf1',
           's': 'qf1',
           't': 'qf1',
           'u': 'qf1',
           'v': 'qf1',
           'w': 'qf1',
           'x': 'qf1',
           'y': 'qf1',
           'z': 'qf1',
           'A': 'qf1',
            'B': 'qf1',
            'C': 'qf1',
            'D': 'qf1',
            'E': 'qf1',
            'F': 'qf1',
            'G': 'qf1',
            'H': 'qf1',
            'I': 'qf1',
            'J': 'qf1',
            'K': 'qf1',
            'L': 'qf1',
            'M': 'qf1',
            'N': 'qf1',
            'O': 'qf1',
            'P': 'qf1',
            'Q': 'qf1',
            'R': 'qf1',
            'S': 'qf1',
            'T': 'qf1',
            'U': 'qf1',
            'V': 'qf1',
            'W': 'qf1',
            'X': 'qf1',
            'Y': 'qf1',
            'Z': 'qf1',
            '"': 'qf1',
            ':': 'qf1',
           '0': 'qf3',
           '1': 'qf3',
           '2': 'qf3',
           '3': 'qf3',
           '4': 'qf3',
           '5': 'qf3',
           '6': 'qf3',
           '7': 'qf3',
           '8': 'qf3',
           '9': 'qf3',
           '-': 'qf5',
           '=': 'qf7',
           '*': 'qf7',
           '/': 'qf7',
           '%': 'qf7',
           '>': 'qf7',
           '<': 'qf7',
           '^': 'qf7', 
           '+': 'qf9',
           '&': 'q2',
           '|': 'q3',
           ',': 'qf12',
           ';': 'qf12',
           '(': 'qf12',
           ')': 'qf12',
           '{': 'qf12',
           '}': 'qf12',
           '[': 'qf12',
           ']': 'qf12'},
    'q1': {'0': 'qf4',
           '1': 'qf4',
           '2': 'qf4',
           '3': 'qf4',
           '4': 'qf4',
           '5': 'qf4',
           '6': 'qf4',
           '7': 'qf4',
           '8': 'qf4',
           '9': 'qf4'},
    'qf1': {'a': 'qf1',
            'b': 'qf1',
            'c': 'qf1',
            'd': 'qf1',
            'e': 'qf1',
            'f': 'qf1',
            'g': 'qf1',
            'h': 'qf1',
            'i': 'qf1',
            'j': 'qf1',
            'k': 'qf1',
            'l': 'qf1',
            'm': 'qf1',
            'n': 'qf1',
            'o': 'qf1',
            'p': 'qf1',
            'q': 'qf1',
            'r': 'qf1',
            's': 'qf1',
            't': 'qf1',
            'u': 'qf1',
            'v': 'qf1',
            'w': 'qf1',
            'x': 'qf1',
            'y': 'qf1',
            'z': 'qf1',
            'A': 'qf1',
            'B': 'qf1',
            'C': 'qf1',
            'D': 'qf1',
            'E': 'qf1',
            'F': 'qf1',
            'G': 'qf1',
            'H': 'qf1',
            'I': 'qf1',
            'J': 'qf1',
            'K': 'qf1',
            'L': 'qf1',
            'M': 'qf1',
            'N': 'qf1',
            'O': 'qf1',
            'P': 'qf1',
            'Q': 'qf1',
            'R': 'qf1',
            'S': 'qf1',
            'T': 'qf1',
            'U': 'qf1',
            'V': 'qf1',
            'W': 'qf1',
            'X': 'qf1',
            'Y': 'qf1',
            'Z': 'qf1',
            '0': 'qf2',
            '1': 'qf2',
            '2': 'qf2',
            '3': 'qf2',
            '4': 'qf2',
            '5': 'qf2',
            '6': 'qf2',
            '7': 'qf2',
            '8': 'qf2',
            '9': 'qf2',
            '_': 'qf1',
            '"': 'qf1'},
    'qf2': {'0': 'qf2',
            '1': 'qf2',
            '2': 'qf2',
            '3': 'qf2',
            '4': 'qf2',
            '5': 'qf2',
            '6': 'qf2',
            '7': 'qf2',
            '8': 'qf2',
            '9': 'qf2'},
    'qf3': {'.': 'q1',
            '0': 'qf3',
           '1': 'qf3',
           '2': 'qf3',
           '3': 'qf3',
           '4': 'qf3',
           '5': 'qf3',
           '6': 'qf3',
           '7': 'qf3',
           '8': 'qf3',
           '9': 'qf3',},
    'qf4': {'0': 'qf4',
            '1': 'qf4',
            '2': 'qf4',
            '3': 'qf4',
            '4': 'qf4',
            '5': 'qf4',
            '6': 'qf4',
            '7': 'qf4',
            '8': 'qf4',
            '9': 'qf4'},
    'qf5': {'0': 'qf3',
            '1': 'qf3',
            '2': 'qf3',
            '3': 'qf3',
            '4': 'qf3',
            '5': 'qf3',
            '6': 'qf3',
            '7': 'qf3',
            '8': 'qf3',
            '9': 'qf3',
            '-': 'qf6',
            '=': 'qf6'},
    'qf7': {'=': 'qf8',
            '-': 'qf7',
            '>': 'qf7'},
    'qf9': {'=': 'qf10',
            '+': 'q10'}
}  # fecha o dicionário


# -------------------------------------------------------------------
# ------------------------- Palavra reservada -----------------------

reservadas = [
    'inteiro', 'real', 'caractere', 'def_var' 
    'logico','falso', 'verdadeiro',
    'escreva', 'escreval','algoritmo',
    'inicio', 'fimalgoritmo', 'var', 
    'leia', 'se', 'entao', 'senao', 'fimse',
    'escolha', 'caso', 'para', 'ate',
    'faca', 'fimpara', 'de', 'enquanto',
    'fimenquanto', 'repita', 'fimrepita', 'interrompa',
    'procedimento', 'fimprocedimento','funcao', 'fimfuncao',
    'retorne', 'abs', 'exp', 'quad', 'raizq', 'rand'
]

# -------------------------------------------------------------------
# ------------------------- Analisador Léxico -----------------------


def lexico(lista):

    # inicializando a tabela de símbolos como sendo uma lista vazia
    tabela_simbolos = []

    # ele pega palavra por palavra da lista de palavras
    # gerada por cada linha do arquivo fonte
    for palavra in lista:

        # estado inicial
        estado = 'q0'

        try:
            for letra in palavra:
                estado = transicao[estado][letra]

            # chegou ao final porém num estado diferente de qf
            if not estado.startswith('qf'):
                print(f'Erro na palavra: {palavra}\n')
                return 'Erro'  # pára a execução do programa

        except:     # caso não exista uma transição definida
            print(f'Erro na palavra: {palavra}\n')
            return 'Erro'  # pára a execução do programa

        # chegou ao final da cadeia  num estado qf,
        # então podemos classificar

        if (estado == 'qf1'):
            if (palavra in reservadas):
                tabela_simbolos.append([palavra, palavra.upper()])
            elif(palavra in ['MOD']):
                tabela_simbolos.append([palavra, 'OP_ARIT'])
            elif(palavra in ['nao', 'ou', 'e', 'xou']):
                tabela_simbolos.append([palavra, 'OP_LOG'])
            elif(palavra in [':']):
                tabela_simbolos.append([palavra, 'OP_ATRIB'])
            else:
                tabela_simbolos.append([palavra, 'VAR'])
        elif (estado == 'qf2'):
            tabela_simbolos.append([palavra, 'VAR'])
        elif (estado == 'qf3'):
            tabela_simbolos.append([palavra, 'VALOR_INT'])
        elif (estado == 'qf4'):
            tabela_simbolos.append([palavra, 'VALOR_REAL'])
        elif (estado == 'qf5'):
            tabela_simbolos.append([palavra, 'OP_ARIT'])
        elif (estado == 'qf6'):
            if (palavra == '--'):
                tabela_simbolos.append([palavra, 'OP_UNI'])
            else:
                tabela_simbolos.append([palavra, 'OP_ATRIB'])
        elif (estado == 'qf7'):
            if (palavra in ['*', '/', '%', '^']):
                tabela_simbolos.append([palavra, 'OP_ARIT'])
            elif (palavra in ['>', '<', '=', '<>']):
                tabela_simbolos.append([palavra, 'OP_REL'])
            elif (palavra == '!'):
                tabela_simbolos.append([palavra, 'OP_NEG'])
            else:
                tabela_simbolos.append([palavra, 'OP_ATRIB'])
        elif (estado == 'qf8'):
            if (palavra in ['*=', '/=', '%=']):
                tabela_simbolos.append([palavra, 'OP_ATRIB'])
            else:
                tabela_simbolos.append([palavra, 'OP_REL'])
        elif (estado == 'qf9'):
            tabela_simbolos.append([palavra, 'OP_ARIT'])
        elif (estado == 'qf10'):
            if (palavra == '++'):
                tabela_simbolos.append([palavra, 'OP_UNI'])
            else:
                tabela_simbolos.append([palavra, 'OP_ATRIB'])
        elif (estado == 'qf11'):
            tabela_simbolos.append([palavra, 'OP_LOG'])
            if (palavra == ','):
                tabela_simbolos.append([palavra, 'OP_SEP'])
            elif (palavra == ';'):
                tabela_simbolos.append([palavra, 'OP_FIM'])
            elif (palavra == '('):
                tabela_simbolos.append([palavra, 'ABRE'])
            elif (palavra == ')'):
                tabela_simbolos.append([palavra, 'FECHA'])
            elif (palavra == '{'):
                tabela_simbolos.append([palavra, 'ABRE_CHAVE'])
            else:
                tabela_simbolos.append([palavra, 'FECHA_CHAVE'])
        # match estado:  # switch
        #   case 'qf1':
        #       if palavra in reservada:
        #           tabela_simbolos.append([palavra, palavra])
        #        else:
        #            tabela_simbolos.append([palavra, 'var'])

        #    case 'qf2': tabela_simbolos.append([palavra, 'var'])
        #    case 'qf3': tabela_simbolos.append([palavra, 'msg'])
        #    case 'qf4': tabela_simbolos.append([palavra, 'valor'])
        #    case 'qf5': tabela_simbolos.append([palavra, 'valor'])
        #    case 'qf6': tabela_simbolos.append([palavra, 'op_arit'])
        #    case 'qf7': tabela_simbolos.append([palavra, 'op_arit'])
        #    case 'qf8': tabela_simbolos.append([palavra, 'compara'])
        #    case 'qf9': tabela_simbolos.append([palavra, 'compara'])
        #    case 'qf10': tabela_simbolos.append([palavra, 'compara'])
        #    case 'qf11': tabela_simbolos.append([palavra, 'atrib'])
        #    case 'qf12': tabela_simbolos.append([palavra, '('])
        #    case 'qf13': tabela_simbolos.append([palavra, ')'])

    return tabela_simbolos

# -----------------------------------------------------------
# ----------------------------------------------------------
# -------------------Analisador Sintatico--------------------

transicao_pilha = {
    'algoritmo': {'S': ['MSG', 'VAR', 'COMANDOS']},
    'msg': {'MSG': []},
    'def_var': {'VAR': ['VARS'],
                'VARS' : ['VARS'],
                'COMANDOS' : ['COMANDOS']},
    'var': {'VAR' : ['DOIS_PONTOS',  'TIPO_VAR',  'VARS'],
            'VARS': ['DOIS_PONTOS',  'TIPO_VAR',  'VARS'],
            'COMANDOS' : ['DOIS_PONTOS',  'TIPO_VAR',  'COMANDOS']},
    'inicio': {'VARS': [],
               'VAR': []},
    'dois_pontos': {'DOIS_PONTOS': []},
    'tipo_var': {'TIPO_VAR': []},
    'fimalgoritmo': {'COMANDOS': []},
    'inteiro': {'TIPO_VAR': []},
    'real': {'TIPO_VAR': []},
    'logico': {'TIPO_VAR': []},
    'caractere': {'TIPO_VAR': []},
    'leia': {'COMANDOS': ['ABRE', 'EXPRESSAO',  'FECHA',  'COMANDOS']},
    '(': {'ABRE': []},
    ')': {'FECHA': []},
    'escreva': {'COMANDOS': ['ABRE', 'EXPRESSAO', 'FECHA', 'COMANDOS']},
    'atrib': {'OP_ATRIB': []},
    'valor': {'ATRIBUICAO': [],
              'EXPRESSAO': [],
              'VALORES': [],
              'VALOR': []},
    'verdadeiro': {'ATRIBUICAO': [],
                   'VALORES': []},
    'falso': {'ATRIBUICAO': [],
              'VALORES': []},
    'op_arit': {'OP_ARIT': []},
    'se': {'COMANDOS': ['ABRE',  'COMPARACAO',
                        'FECHA',  'ENTAO',
                        'COMANDOS', 'COMANDOS']},
    'fimse': {'COMANDOS': []},
    'e': {'LOGICO': []},
    'ou': {'LOGICO': []},
    'compara': {'COMPARA': []},
    'entao': {'ENTAO': []},
    'senao': {'COMANDOS': ['COMANDOS']},
    'para': {'COMANDOS': ['VARIAVEL',  'DE', 'VALOR',  'ATE',  'VALOR',  'FACA', 'COMANDOS',  'COMANDOS']},
    'fimpara': {'COMANDOS': []},
    'de': {'DE': []},
    'ate': {'ATE': []},
    'faca': {'FACA': []},
    'enquanto': {'COMANDOS': ['ABRE',  'COMPARACAO',  'FECHA',   'FACA',  'COMANDOS',  'COMANDOS']},
    'fimenquanto': {'COMANDOS': []},
    'senao': {'COMANDOS': ['COMANDOS']},
    'repita': {'COMANDOS': ['COMANDOS']},
    'fimrepita': {'COMANDOS': []},
    'interrompa': {'COMANDOS': ['COMANDOS']},
    'procedimento': {'COMANDOS': ['NOME_PROC', 'ABRE', 'EXPRESSAO', 'FECHA', 'COMANDOS', 'COMANDOS']},
    'fimprocedimento': {'COMANDOS': []},
    'funcao': {'COMANDOS': ['NOME_FUNC', 'ABRE', 'EXPRESSAO', 'FECHA', 'OP_ATRIB', 'TIPO', 'COMANDOS']},
    'fimfuncao': {'COMANDOS': []},
    'retorne' : {'COMANDOS': ['COMANDOS']},
    'abs' : {'COMANDOS' : ['ABRE', 'EXPRESSAO', 'FECHA', 'COMANDOS']},
    'exp' : {'COMANDOS' : ['ABRE', 'EXPRESSAO', 'FECHA', 'COMANDOS']},
    'raizq' : {'COMANDOS' : ['ABRE', 'EXPRESSAO', 'FECHA','COMANDOS']},
    'rand' : {'COMANDOS' : ['ABRE', 'EXPRESSAO', 'FECHA', 'COMANDOS']},
    'expressao' : {'EXPRESSAO' : []},
    'comparacao' : {'COMPARACAO' : []},
    'proc' : {'NOME_PROC' : []}
}


def sintatico(tabela_simbolos):

    # as trnsição do autômato com pilha ocorrem no estado q1
    estado = 'q1'

    # a transição de q0 para q1 acrescenta a variável S no topo pilha
    pilha = ['S']

    try:
        # vai percorrer os terminais da cadeia de entrada sempre buscando uma transição para o terminal
        for terminal in tabela_simbolos:
            topo = pilha.pop()   # remove o elemento do topo da pilha

            print(f'terminal:{terminal}, topo da pilha:{topo}')

            pilha.extend(reversed(transicao_pilha[terminal][topo]))

        # percorri todos os terminais da cadeia - significa que a cadeia está vazia
        if len(pilha) == 0:   # a pilha está vazia
            estado = 'qf'

        # se eu li a cadeia pórem a pilha não estiver vazia não vou para qf e a cadeia rejeita
        if estado != 'qf':
            return 'rejeitado \n'

    # caso leia uma terminal na cadeia não existe nenhuma transição definida para esse terminal
    # a leitura de terminais da cadeia pára
    except:
        return 'rejeitado'

    return 'aceito'

######################################################


# ----------- Definição da interface ------------------

# definição da barra de menu

menu_itens = [['&Arquivo', ['&Novo', '---', 'A&brir',
                            '&Salvar', '---', 'Sair']],
              ['Compilador', ['&Léxico', '---', '&Sintático']],
              ['A&juda', ['S&intaxe']]
              ]

# layout
sg.theme('BrownBlue')
layout = [[sg.Menu(menu_itens)],
          [sg.Multiline('', key='entrada', size=(80, 40)),
           sg.Output(key='saida', size=(80, 40))],
          ]

# Janela
janela = sg.Window('VisuAlg', layout)


# Eventos
while True:
    evento, valores = janela.read()
    if evento == sg.WIN_CLOSED:
        break
    if evento == 'Novo':
        janela['entrada'].update('')

    if evento == 'Abrir':
        nome_arquivo = sg.popup_get_file('Informe o nome do arquivo',
                                         title='Abrir arquivo',
                                         file_types=(('VisuAlg', '*.txt'),))
        arquivo = open(nome_arquivo, "r")
        conteudo = ''
        for linha in arquivo.readlines():
            conteudo = conteudo + linha
        janela['entrada'].update(conteudo)
        arquivo.close()

    if evento == 'Salvar':
        nome_arquivo = sg.popup_get_file('Informe o nome do arquivo',
                                         title='Salvar arquivo',
                                         save_as=True,
                                         file_types=(('VisuAlg', '*.txt'),))
        arquivo = open(nome_arquivo, "w")
        arquivo.writelines(valores['entrada'])
        arquivo.close()

    if evento == 'Sair':
        break

    if evento == 'Léxico':
        janela['saida'].update('')
        lexemas = []
        conteudo = valores['entrada']
        lexemas.extend(conteudo.split())
        resultado_lexico = lexico(lexemas)
        if resultado_lexico == 'Erro':
            print('Corrgir código')
        else:
            print(resultado_lexico)

    if evento == 'Sintático':
        janela['saida'].update('')
        sint = []
        conteudo = valores['entrada']
        sint.extend(conteudo.split())
        resultado_sintatico = sintatico(sint)
        if resultado_sintatico == 'aceito':
            print('aceito')
        else:
            print('rejeitado')

janela.close()
