import re
import PySimpleGUI as sg

class SemanticAnalyzer:
    def __init__(self, code):  
        self.code = code
        self.variables = {}
        self.errors = []
        self.reserved_words = ['inteiro', 'real', 'caractere', 'def_var' 
    'logico','falso', 'verdadeiro',
    'escreva', 'escreval','algoritmo',
    'inicio', 'fimalgoritmo', 'var', 
    'leia', 'se', 'entao', 'senao', 'fimse',
    'escolha', 'caso', 'para', 'ate',
    'faca', 'fimpara', 'de', 'enquanto',
    'fimenquanto', 'repita', 'fimrepita', 'interrompa',
    'procedimento', 'fimprocedimento','funcao', 'fimfuncao',
    'retorne', 'abs', 'exp', 'quad', 'raizq', 'rand']



    def analyze(self):
        lines = self.code.splitlines()
        in_var_section = False
        has_declared_vars = False

        for line in lines:
            line = line.strip()
            
            if line.lower() == 'var':
                in_var_section = True
                continue

            if line.lower() == 'inicio':
                in_var_section = False
                if not has_declared_vars:
                    self.errors.append("Erro: Nenhuma variável declarada na seção 'var'.")
                continue

            if in_var_section:
                has_declared_vars = True
                self._process_declaration(line)
            else:
                self._process_expression(line)

        return self.errors

    def _process_declaration(self, line):
        match = re.match(r'(\w+)\s*:\s*(inteiro|real)\s*;', line, re.IGNORECASE)
        if match:
            var_name, var_type = match.groups()
            var_name = var_name.lower()

            # Verifica se a variável é uma palavra reservada
            if var_name in self.reserved_words:
                self.errors.append(f"Erro: '{var_name}' é uma palavra reservada e não pode ser usada como nome de variável.")
                return

            # Verifica se a variável já foi declarada
            if var_name in self.variables:
                self.errors.append(f"Erro: Variável '{var_name}' já foi declarada.")
            else:
                self.variables[var_name] = var_type

    def _process_expression(self, line):
        match = re.match(r'(\w+)\s*=\s*(.+);', line, re.IGNORECASE)
        if match:
            var_name, expression = match.groups()
            var_name = var_name.lower()

            if var_name in self.reserved_words:
                self.errors.append(f"Erro: '{var_name}' é uma palavra reservada e não pode ser usada como nome de variável.")
                return


            if var_name not in self.variables:
                self.errors.append(f"Erro: Variável '{var_name}' não foi declarada antes de ser usada.")

            self._validate_expression(expression, var_name)

    def _validate_expression(self, expression, target_var):
        target_type = self.variables.get(target_var, None)
        tokens = re.split(r'[+\-*/()]', expression)

        for token in tokens:
            token = token.strip()
            if not token:
                continue

            if re.match(r'\d+(\.\d+)?', token):
                if target_type == 'inteiro' and '.' in token:
                    self.errors.append(f"Erro: Atribuição de valor real a variável '{target_var}' do tipo inteiro.")
                continue

            if token.lower() in self.variables:
                var_type = self.variables[token.lower()]
                if target_type == 'inteiro' and var_type == 'real':
                    self.errors.append(f"Erro: Incompatibilidade de tipos. Variável '{target_var}' (inteiro) não pode receber valor de variável '{token}' (real).")
            elif token.lower() not in ['exp', 'log', 'ln']:
                self.errors.append(f"Erro: Variável ou função '{token}' não foi declarada ou não existe.")

# Interface gráfica 
menu_itens = [['&Arquivo', ['&Novo', '---', 'A&brir', '&Salvar', '---', 'Sair']],
              ['Compilador', ['&Semantico']],
              ['A&juda', ['S&intaxe']]]

sg.theme('BrownBlue')
layout = [[sg.Menu(menu_itens)],
          [sg.Multiline('', key='entrada', size=(80, 40)),
           sg.Output(key='saida', size=(80, 40))]]

janela = sg.Window('VisuAlg', layout)

while True:
    evento, valores = janela.read()
    if evento == sg.WIN_CLOSED:
        break
    if evento == 'Novo':
        janela['entrada'].update('')

    if evento == 'Abrir':
        nome_arquivo = sg.popup_get_file('Informe o nome do arquivo', title='Abrir arquivo',
                                         file_types=(('VisuAlg', '*.txt'),))
        if nome_arquivo:
            with open(nome_arquivo, "r") as arquivo:
                conteudo = arquivo.read()
            janela['entrada'].update(conteudo)

    if evento == 'Salvar':
        nome_arquivo = sg.popup_get_file('Informe o nome do arquivo', title='Salvar arquivo',
                                         save_as=True, file_types=(('VisuAlg', '*.txt'),))
        if nome_arquivo:
            with open(nome_arquivo, "w") as arquivo:
                arquivo.write(valores['entrada'])

    if evento == 'Sair':
        break

    if evento == 'Semantico':
        janela['saida'].update('')
        conteudo = valores['entrada']
        analyzer = SemanticAnalyzer(conteudo)  # Passa o conteúdo como string
        errors = analyzer.analyze()
        if errors:
            for error in errors:
                print(error)
        else:
            print("Nenhum erro encontrado. Código está semanticamente correto.")
