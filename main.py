import urllib.request  # Biblioteca estándar para solicitudes HTTP

def trivia_fetch(num):
    """
    Toma un número entero y devuelve un diccionario con trivia sobre ese número.
    Usa Numbers API[](http://numbersapi.com) con urllib.request.
    """
    # Verifica que el input sea un entero
    if not isinstance(num, int):
        return {
            'number': num,
            'fact': 'Error: El input debe ser un número entero.'
        }
    
    # Construye la URL para la API
    url = f"http://numbersapi.com/{num}/trivia"
    
    try:
        # Hace la solicitud GET a la API
        with urllib.request.urlopen(url) as response:
            fact_text = response.read().decode('utf-8').strip()
        # Devuelve el diccionario con la trivia
        return {
            'number': num,
            'fact': fact_text if fact_text else f"No se encontró trivia específica para {num}."
        }
    except urllib.error.URLError:
        # En caso de error (ej. sin conexión), devuelve un diccionario por defecto
        return {
            'number': num,
            'fact': f"No se pudo obtener trivia para {num} debido a un error de conexión."
        }

def main():
    """
    Lógica interactiva del programa. Pide un número al usuario y muestra la trivia.
    """
    print("¡Bienvenido al Quiz de Trivia Numérica!")
    print("Ingresa un número entero para obtener un hecho interesante, o 'salir' para terminar.")
    
    while True:
        try:
            user_input = input("Ingresa un número entero: ")
            if user_input.lower() == 'salir':
                print("¡Gracias por jugar!")
                break
            num = int(user_input)
            trivia = trivia_fetch(num)
            print(f"\nNúmero: {trivia['number']}")
            print(f"Trivia: {trivia['fact']}\n")
        except ValueError:
            print("Por favor, ingresa un número entero válido o 'salir'.")

if __name__ == "__main__":
    main()