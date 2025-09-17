class Parser:
    def __init__(self, input_string):
        # Eliminar espacios y convertir a lista de tokens
        self.tokens = list(input_string.replace(" ", ""))
        self.pos = 0
        self.preanalisis = self.tokens[0] if self.tokens else None
        self.error = False
    
    def coincidir(self, expected):
        if self.preanalisis == expected:
            self.pos += 1
            if self.pos < len(self.tokens):
                self.preanalisis = self.tokens[self.pos]
            else:
                self.preanalisis = None
        else:
            print(f"Error: Se esperaba '{expected}', pero se encontró '{self.preanalisis}'")
            self.error = True
    
    def digito(self):
        if self.preanalisis and self.preanalisis in '123456789':
            self.coincidir(self.preanalisis)
        else:
            print(f"Error: Se esperaba un dígito (1-9), pero se encontró '{self.preanalisis}'")
            self.error = True
    
    def factor(self):
        if self.preanalisis == '(':
            self.coincidir('(')
            self.expr()
            self.coincidir(')')
        elif self.preanalisis and self.preanalisis in '123456789':
            self.digito()
        else:
            print(f"Error en factor: Se esperaba '(' o dígito, pero se encontró '{self.preanalisis}'")
            self.error = True
    
    def term_prime(self):
        if self.preanalisis == '*':
            self.coincidir('*')
            self.factor()
            self.term_prime()
        elif self.preanalisis == '/':
            self.coincidir('/')
            self.factor()
            self.term_prime()
        else:
            # Producción ε (cadena vacía)
            pass
    
    def term(self):
        self.factor()
        self.term_prime()
    
    def expr_prime(self):
        if self.preanalisis == '+':
            self.coincidir('+')
            self.term()
            self.expr_prime()
        elif self.preanalisis == '-':
            self.coincidir('-')
            self.term()
            self.expr_prime()
        else:
            # Producción ε (cadena vacía)
            pass
    
    def expr(self):
        self.term()
        self.expr_prime()
    
    def parse(self):
        print(f"\nAnalizando: {''.join(self.tokens)}")
        print("-" * 40)
        
        self.expr()
        
        # Verificar si se consumieron todos los tokens
        if self.preanalisis is not None and not self.error:
            print(f"Error: Tokens adicionales no procesados: '{self.preanalisis}'")
            self.error = True
        
        if not self.error:
            print("-" * 40)
            print("¡Análisis completado exitosamente!")
            print("La cadena pertenece al lenguaje")
            return True
        else:
            print("-" * 40)
            print("La cadena NO pertenece al lenguaje")
            return False

def main():
    print("ANALIZADOR SINTÁCTICO DE EXPRESIONES ARITMÉTICAS")
    print("=" * 50)
    print("SUMA | + |")
    print("RESTA | - |")
    print("MULTIPLICACIÓN | * |")
    print("DIVISION | / |")
    print("1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9")
    print("=" * 50)
    print("Nota: ε representa la cadena vacía")
    print("=" * 50)
    
    while True:
        print("\n" + "=" * 50)
        cadena = input("Ingrese una expresión (o 'salir' para terminar): ")
        
        if cadena.lower() == 'salir':
            print("¡Hasta luego!")
            break
        
        if not cadena.strip():
            print("Por favor, ingrese una expresión válida.")
            continue
        
        parser = Parser(cadena)
        resultado = parser.parse()
        
        print(f"\nResultado: {'VÁLIDA' if resultado else 'INVÁLIDA'}")

if __name__ == "__main__":
    main()