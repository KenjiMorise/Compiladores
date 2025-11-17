import PySimpleGUI as sg

def visualg_to_c(visualg_code):
    """Converte código Visualg para C."""
    
    translations = {
        "inicio": "{",
        "fimalgoritmo": "",
        "algoritmo": "// Algoritmo",
        "var": "// Declaração de variáveis",
        "inteiro": "int",
        "real": "float",
        "logico": "bool",
        "caractere": "char",
        "escreval": "printf",
        "escreva": "printf",
        "leia": "scanf",
        "de " : " = ",
        "<- " : " = ",

        "se ": "if(",
        "entao": "){",
        "senao": "} else {",
        "fimse": "}",
        "para ": "for(",
        "faca": "){",
        "fimpara": "}",
        "enquanto ": "while(",
        "fimenquanto": "}",
        "repita": "do {",
        "fimrepita": "} while",
        "ate ": ";",
        "fimescolha": "}",
        "interrompa": "break;",

        "procedimento": "void",
        "fimprocedimento": "}",
        "funcao": "// Função",
        "fimfuncao": "}",
        "retorne": "return",

        "abs": "abs",
        "exp": "exp",
        "quad": "pow",
        "raizq": "sqrt",
        "rand": "rand"
    }

    format_specifiers = {
        "inteiro": "%d",
        "real": "%f",
        "caractere": "%c"
    }

    c_code = "#include <stdio.h>\n#include <stdbool.h>\n#include <math.h>\n#include <stdlib.h>\n\nint main(){ "

    variable_declaration = False
    variable_types = {}  
    first_leia = True

    for line in visualg_code.splitlines():
        stripped_line = line.strip()

        if stripped_line.startswith("var"):
            variable_declaration = True
            continue

        if variable_declaration:
            if stripped_line == "inicio":
                variable_declaration = False
                c_code += "\n"
                continue
        
            parts = stripped_line.split(":")
            if len(parts) == 2:
                var_names = [var.strip() for var in parts[0].split(",")]
                var_type = parts[1].strip()
                for var_name in var_names:
                    variable_types[var_name] = var_type  
                    c_code += f"    {translations.get(var_type, var_type)} {var_name};\n"
            continue

       
        if "para" in stripped_line and "faca" in stripped_line:
            parts = stripped_line.replace("para", "").replace("faca", "").strip().split(" de ")
            var, range_part = parts[0].strip(), parts[1].strip()
            start, end = range_part.split(" ate ")
            stripped_line = f"for({var} = {start.strip()}; {var} <= {end.strip()}; {var}++) {{"
        
        
        
        for key, value in translations.items():
            stripped_line = stripped_line.replace(key, value)

        
        if stripped_line.startswith("if(") and "=" in stripped_line:
            stripped_line = stripped_line.replace("=", "==")
        
        if stripped_line.startswith("while(") and "=" in stripped_line:
            stripped_line = stripped_line.replace("=", "==")
        
        if "scanf" in stripped_line:
            if not first_leia:
                c_code += "    getchar();\n"  
            else:
                first_leia = False

        if "=" in stripped_line and "if" not in stripped_line and "for" not in stripped_line and "while" not in stripped_line:
            stripped_line += ";"
            
        if "scanf" in stripped_line:
            variable_name = stripped_line.split("(")[1].split(")")[0].strip()

            
            var_type = variable_types.get(variable_name)

            if var_type:
                format_specifier = format_specifiers.get(var_type, "%s")  
                stripped_line = stripped_line.replace(variable_name, f"\"{format_specifier}\", &{variable_name}")
            else:
                stripped_line = stripped_line.replace(variable_name, f"\"%s\", &{variable_name}")

        
        if any(word in stripped_line for word in ["printf", "scanf", "int", "float", "bool", "char", "break", "return", "sqrt", "pow", "abs", "exp"]):
            stripped_line += ";"

        c_code += stripped_line + "\n"

    c_code += "\n    return 0;\n}"

    return c_code


# Interface gráfica 
menu_itens = [['&Arquivo', ['&Novo', '---', 'A&brir', '&Salvar', '---', 'Sair']],
              ['Compilador', ['&Código']],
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

    
    if evento == 'Código':
        visualg_code = valores['entrada']  # Pega o código Visualg da caixa de entrada
        c_code = visualg_to_c(visualg_code)  # Converte para código C
        janela['saida'].update(c_code)  # Exibe o código C na caixa de saída

