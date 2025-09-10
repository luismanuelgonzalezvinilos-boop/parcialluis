import re

# Palabras reservadas y regex
RESERVADAS = {"INSERT", "SHOW", "estudiante", "curso"}
REGEX_ESTUDIANTE = re.compile(r"^202[0-9]-[0-9]{5}$")
REGEX_CURSO = re.compile(r"^[A-Z]{3}[0-9]{3}$")

def analisis_lexico(linea):
    tokens = linea.replace(";", "").split()
    resultado = []
    for t in tokens:
        if t in RESERVADAS:
            resultado.append((t, "reservada"))
        elif REGEX_ESTUDIANTE.match(t):
            resultado.append((t, "codigo_estudiante"))
        elif REGEX_CURSO.match(t):
            resultado.append((t, "codigo_curso"))
        elif t.isalpha():
            resultado.append((t, "identificador"))
        else:
            resultado.append((t, "error"))
    return resultado

def analisis_sintactico(linea):
    if not linea.strip().endswith(";"):
        return "Error: falta punto y coma (;)"
    
    tokens = linea.replace(";", "").split()
    
    if tokens[0] == "INSERT" and tokens[1] == "estudiante":
        if len(tokens) == 4 and REGEX_ESTUDIANTE.match(tokens[3]):
            return "Instrucción válida: ejecutada"
        else:
            return "Error: formato de estudiante inválido"
    
    elif tokens[0] == "INSERT" and tokens[1] == "curso":
        if len(tokens) == 4 and REGEX_CURSO.match(tokens[3]):
            return "Instrucción válida: ejecutada"
        else:
            return f"Error: código de curso inválido ({tokens[-1]})"
    
    elif tokens[0] == "SHOW" and tokens[1] == "estudiante":
        if len(tokens) == 3:
            return "Instrucción válida: ejecutada"
        else:
            return "Error: formato SHOW estudiante incorrecto"
    
    elif tokens[0] == "SHOW" and tokens[1] == "curso":
        if len(tokens) == 3 and REGEX_CURSO.match(tokens[2]):
            return "Instrucción válida: ejecutada"
        else:
            return f"Error: código de curso inválido ({tokens[-1]})"
    
    else:
        return "Error: instrucción no reconocida"

print("=== MiniSQL-U ===")
print("Escribe tus instrucciones (ej: INSERT estudiante Juan 2025-12345;)")
print("Escribe 'salir' para terminar.\n")

while True:
    linea = input("👉 Instrucción: ")
    if linea.lower() == "salir":
        print("👋 Programa finalizado.")
        break
    print("🔹 Léxico:", analisis_lexico(linea))
    print("🔹 Resultado:", analisis_sintactico(linea))
    print("-" * 50)
