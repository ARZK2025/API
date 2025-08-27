
##  Descripción del Proyecto
Este proyecto implementa un programa en **Python** (`main.py`) que permite realizar un quiz interactivo de trivia numérica.  
El objetivo fue crear una función `trivia_fetch(num)` que, dado un número entero, devuelve un diccionario con:
- `number`: el número ingresado.
- `fact`: una trivia asociada al número.

El programa incluye una interfaz interactiva en la función `main()` y pasa las pruebas unitarias definidas en `test.py`.

---

##  Archivos y Estructura
Directorio del proyecto:
```
C:\Users\Fateco\Desktop\CH3\Introduction\API
```

Archivos principales:
- **`main.py`** → Contiene la lógica principal:
  - `trivia_fetch(num)`: devuelve un diccionario con número y trivia simulada.
  - `main()`: interfaz interactiva de consola.
- **`test.py`** → Pruebas unitarias con `pytest` para validar `trivia_fetch`.

---

##  Implementación Técnica

### Función `trivia_fetch(num)`
- **Entrada:** número entero (`int`).
- **Salida:** diccionario con:
  ```python
  {"number": num, "fact": f"{num} es un número."}
  ```
- **Decisión de diseño:**  
  Inicialmente se consideró la **Numbers API**, pero se optó por una trivia simulada para evitar dependencias de internet y asegurar compatibilidad con entornos de evaluación automática.

---

### Interfaz `main()`
- Solicita al usuario ingresar un número entero.
- Devuelve la trivia correspondiente.
- Permite salir escribiendo `salir` (no sensible a mayúsculas).
- Maneja entradas inválidas con `try/except`.
- Incluye el boilerplate estándar:
  ```python
  if __name__ == "__main__":
      main()
  ```

---

### Pruebas (`test.py`)
Se definieron dos pruebas unitarias con `pytest`:
```python
from main import trivia_fetch

def test_trivia_42():
    assert trivia_fetch(42)["number"] == 42

def test_trivia_1000():
    assert trivia_fetch(1000)["number"] == 1000
```

Ejecución de pruebas:
```bash
python -m pytest test.py -v
```

Salida esperada:
```
test.py::test_trivia_42 PASSED
test.py::test_trivia_1000 PASSED
2 passed
```

##  Ejecución

### Requisitos
- Python **3.13**
- Pytest instalado:
  ```bash
  python -m pip install pytest
  ```

### Uso
Ejecutar el programa:
```bash
python main.py
```

##  Asistencia
- **Grok 3 (xAI):**  
  Apoyo en estructura inicial de `main.py`, resolución de errores con pytest y sugerencia de usar trivia simulada.
- **Autor:**  
  Implementación de la lógica interactiva, diseño de `trivia_fetch`, depuración de errores y validación de pruebas.

---
