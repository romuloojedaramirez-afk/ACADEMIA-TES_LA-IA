# 🐍 Módulo 2 — Python para IA
## Plan Junior IA · Academia Neuro IA · TES-LA PRO
### Semanas 3–4 | Programación básica aplicada a proyectos de IA

---

## 🎯 Objetivos del módulo

Al terminar este módulo, el alumno será capaz de:

- Instalar Python y configurar su entorno de trabajo
- Usar variables, tipos de datos y funciones en Python
- Trabajar con listas, diccionarios y bucles
- Leer y escribir datos desde la terminal
- Crear un mini proyecto funcional en Python

---

## ⚙️ Configuración del entorno

### 1. Instalar Python

1. Ve a [python.org/downloads](https://python.org/downloads)
2. Descarga Python 3.11 o superior
3. Durante la instalación, marca ✅ **"Add Python to PATH"**
4. Verifica la instalación:

```bash
python --version
# Debe mostrar: Python 3.11.x
```

### 2. Instalar VS Code

1. Ve a [code.visualstudio.com](https://code.visualstudio.com)
2. Descarga e instala VS Code
3. Abre VS Code e instala la extensión **Python** (Microsoft)

### 3. Instalar Jupyter

```bash
pip install jupyter notebook
jupyter notebook
```

### 4. Usar Google Colab (alternativa sin instalación)

Si no puedes instalar Python, usa Google Colab:
1. Ve a [colab.research.google.com](https://colab.research.google.com)
2. Inicia sesión con tu cuenta de Google
3. Crea un nuevo notebook y ¡listo!

---

## 📚 Semana 3 — Variables, funciones y tipos de datos

### Variables

Una **variable** es un espacio en memoria donde guardamos información.

```python
# Crear variables
nombre = "Ana"
edad = 15
altura = 1.65
es_estudiante = True

# Mostrar en pantalla
print(nombre)        # Ana
print(edad)          # 15
print(altura)        # 1.65
print(es_estudiante) # True
```

### Tipos de datos

```python
# str — texto (string)
saludo = "Hola, mundo"
lenguaje = 'Python'

# int — número entero
año = 2025
puntos = 100

# float — número decimal
precio = 9.99
temperatura = 36.5

# bool — verdadero o falso
tiene_cuenta = True
es_mayor = False

# Verificar el tipo de una variable
print(type(saludo))      # <class 'str'>
print(type(año))         # <class 'int'>
print(type(precio))      # <class 'float'>
print(type(tiene_cuenta))# <class 'bool'>
```

### Operaciones básicas

```python
# Matemáticas
suma = 10 + 5        # 15
resta = 10 - 3       # 7
multiplicacion = 4 * 6  # 24
division = 15 / 4    # 3.75
division_entera = 15 // 4  # 3
modulo = 15 % 4      # 3 (resto)
potencia = 2 ** 8    # 256

# Con texto (strings)
nombre = "Ana"
apellido = "García"
completo = nombre + " " + apellido  # "Ana García"
repetido = "ja" * 3                 # "jajaja"

# f-strings (la forma moderna)
edad = 15
mensaje = f"Me llamo {nombre} y tengo {edad} años."
print(mensaje)  # Me llamo Ana y tengo 15 años.
```

### Input — leer datos del usuario

```python
# Pedir datos al usuario
nombre = input("¿Cómo te llamas? ")
edad = int(input("¿Cuántos años tienes? "))

print(f"Hola {nombre}, tienes {edad} años.")
print(f"El año que viene tendrás {edad + 1} años.")
```

### Funciones

Una **función** es un bloque de código reutilizable que realiza una tarea específica.

```python
# Definir una función
def saludar(nombre):
    mensaje = f"¡Hola, {nombre}! Bienvenido al Plan Junior IA."
    return mensaje

# Llamar la función
resultado = saludar("Carlos")
print(resultado)  # ¡Hola, Carlos! Bienvenido al Plan Junior IA.

# Función con varios parámetros
def calcular_promedio(nota1, nota2, nota3):
    promedio = (nota1 + nota2 + nota3) / 3
    return round(promedio, 2)

mi_promedio = calcular_promedio(18, 15, 17)
print(f"Tu promedio es: {mi_promedio}")  # Tu promedio es: 16.67

# Función con valor por defecto
def presentarse(nombre, rol="estudiante"):
    return f"Soy {nombre} y soy {rol}."

print(presentarse("Lucía"))              # Soy Lucía y soy estudiante.
print(presentarse("Pedro", "instructor")) # Soy Pedro y soy instructor.
```

---

### 🏋️ Ejercicios — Semana 3

**Ejercicio 1 — Calculadora de edad en Marte**
```python
# Marte tarda 687 días terrestres en orbitar el Sol
# Escribe un programa que convierta la edad en años terrestres
# a años marcianos

def edad_en_marte(edad_terrestre):
    dias_terrestres = edad_terrestre * 365
    años_marte = dias_terrestres / 687
    return round(años_marte, 1)

edad = int(input("¿Cuántos años tienes en la Tierra? "))
print(f"En Marte tendrías {edad_en_marte(edad)} años.")
```

**Ejercicio 2 — Generador de presentación**
```python
# Crea una función que genere una presentación personalizada
# Pide: nombre, edad, ciudad, hobbie favorito
# Genera un párrafo de presentación

def generar_presentacion(nombre, edad, ciudad, hobbie):
    return (
        f"¡Hola! Me llamo {nombre}, tengo {edad} años "
        f"y vivo en {ciudad}. Me encanta {hobbie}. "
        f"Estoy aprendiendo a programar con IA y "
        f"quiero crear proyectos increíbles."
    )

nombre = input("Nombre: ")
edad = input("Edad: ")
ciudad = input("Ciudad: ")
hobbie = input("Hobbie favorito: ")

print("\n" + generar_presentacion(nombre, edad, ciudad, hobbie))
```

**Ejercicio 3 — Conversor de temperaturas**
```python
def celsius_a_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def fahrenheit_a_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

temp = float(input("Ingresa la temperatura en °C: "))
print(f"{temp}°C = {celsius_a_fahrenheit(temp):.1f}°F")
```

---

### 📝 Entregable Semana 3

Sube a GitHub un notebook `.ipynb` con los 3 ejercicios resueltos y agrega:
- Comentarios explicando qué hace cada línea
- Al menos 1 función propia que se te haya ocurrido

---

## 📚 Semana 4 — Listas, bucles y lógica

### Listas

Una **lista** guarda varios valores en orden.

```python
# Crear listas
frutas = ["manzana", "pera", "uva", "mango"]
notas = [18, 15, 20, 12, 17]
mezcla = ["Ana", 15, True, 9.5]

# Acceder a elementos (índice empieza en 0)
print(frutas[0])   # manzana
print(frutas[2])   # uva
print(frutas[-1])  # mango (último elemento)

# Modificar
frutas[1] = "naranja"
print(frutas)  # ['manzana', 'naranja', 'uva', 'mango']

# Agregar y quitar
frutas.append("kiwi")      # agrega al final
frutas.remove("uva")       # elimina por valor
elemento = frutas.pop(0)   # elimina por índice y lo devuelve

# Longitud
print(len(frutas))  # cantidad de elementos

# Otras operaciones útiles
print(max(notas))    # 20
print(min(notas))    # 12
print(sum(notas))    # 82
print(sorted(notas)) # [12, 15, 17, 18, 20]
```

### Diccionarios

Un **diccionario** guarda pares clave–valor.

```python
# Crear un diccionario
alumno = {
    "nombre": "Sofía",
    "edad": 14,
    "ciudad": "Lima",
    "notas": [18, 16, 20],
    "activa": True
}

# Acceder a valores
print(alumno["nombre"])  # Sofía
print(alumno["notas"])   # [18, 16, 20]

# Modificar y agregar
alumno["edad"] = 15
alumno["curso"] = "Plan Junior IA"

# Eliminar
del alumno["activa"]

# Recorrer un diccionario
for clave, valor in alumno.items():
    print(f"{clave}: {valor}")
```

### Condicionales

```python
nota = int(input("Ingresa tu nota (0-20): "))

if nota >= 18:
    calificacion = "Excelente"
elif nota >= 15:
    calificacion = "Bueno"
elif nota >= 11:
    calificacion = "Regular"
else:
    calificacion = "Desaprobado"

print(f"Tu calificación es: {calificacion}")
```

### Bucles

```python
# Bucle for — recorrer una lista
frutas = ["manzana", "pera", "uva"]
for fruta in frutas:
    print(f"Me gusta la {fruta}")

# Bucle for con range
for i in range(5):
    print(f"Vuelta número {i}")  # 0, 1, 2, 3, 4

for i in range(1, 6):
    print(f"Vuelta número {i}")  # 1, 2, 3, 4, 5

# Bucle while
contador = 0
while contador < 5:
    print(f"Contador: {contador}")
    contador += 1

# break y continue
for numero in range(10):
    if numero == 3:
        continue   # salta el 3
    if numero == 7:
        break      # para en el 7
    print(numero)
```

### Manejo de errores

```python
# try / except — evitar que el programa se rompa
try:
    numero = int(input("Ingresa un número: "))
    resultado = 100 / numero
    print(f"100 / {numero} = {resultado}")
except ValueError:
    print("Error: debes ingresar un número entero.")
except ZeroDivisionError:
    print("Error: no se puede dividir entre cero.")
except Exception as e:
    print(f"Error inesperado: {e}")
finally:
    print("Programa terminado.")
```

---

### 🚀 Mini Proyecto — Calculadora de promedio escolar

```python
# ============================================
# Mini Proyecto — Calculadora de Notas
# Plan Junior IA · Módulo 2 · Semana 4
# ============================================

def calcular_promedio(notas):
    """Calcula el promedio de una lista de notas."""
    if len(notas) == 0:
        return 0
    return round(sum(notas) / len(notas), 2)

def obtener_calificacion(promedio):
    """Devuelve la calificación según el promedio."""
    if promedio >= 18:
        return "🏆 Excelente"
    elif promedio >= 15:
        return "✅ Bueno"
    elif promedio >= 11:
        return "⚠️  Regular"
    else:
        return "❌ Desaprobado"

def mostrar_reporte(nombre, notas):
    """Muestra el reporte completo del alumno."""
    promedio = calcular_promedio(notas)
    calificacion = obtener_calificacion(promedio)

    print("\n" + "="*40)
    print(f"  REPORTE DE NOTAS — {nombre.upper()}")
    print("="*40)
    print(f"  Notas ingresadas : {notas}")
    print(f"  Nota más alta    : {max(notas)}")
    print(f"  Nota más baja    : {min(notas)}")
    print(f"  Promedio         : {promedio}")
    print(f"  Calificación     : {calificacion}")
    print("="*40)

# --- Programa principal ---
print("🎓 Calculadora de Notas — Plan Junior IA")
print("-"*40)

nombre = input("Nombre del alumno: ")
cantidad = int(input("¿Cuántas notas vas a ingresar? "))

notas = []
for i in range(1, cantidad + 1):
    try:
        nota = float(input(f"  Nota {i}: "))
        if 0 <= nota <= 20:
            notas.append(nota)
        else:
            print("  ⚠️  La nota debe estar entre 0 y 20. Ignorada.")
    except ValueError:
        print("  ⚠️  Valor inválido. Ignorado.")

if len(notas) > 0:
    mostrar_reporte(nombre, notas)
else:
    print("No se ingresaron notas válidas.")
```

---

### 🏋️ Ejercicios — Semana 4

**Ejercicio 1 — Lista de tareas**
```python
# Crea un programa de lista de tareas que permita:
# 1. Agregar tareas
# 2. Ver todas las tareas
# 3. Marcar tarea como completada
# 4. Salir

tareas = []

while True:
    print("\n¿Qué quieres hacer?")
    print("1. Agregar tarea")
    print("2. Ver tareas")
    print("3. Salir")

    opcion = input("Opción: ")

    if opcion == "1":
        tarea = input("Nueva tarea: ")
        tareas.append({"tarea": tarea, "completada": False})
        print("✅ Tarea agregada.")

    elif opcion == "2":
        if len(tareas) == 0:
            print("No hay tareas aún.")
        else:
            for i, t in enumerate(tareas):
                estado = "✅" if t["completada"] else "⬜"
                print(f"{i+1}. {estado} {t['tarea']}")

    elif opcion == "3":
        print("¡Hasta luego!")
        break
    else:
        print("Opción no válida.")
```

**Ejercicio 2 — Juego de adivinanza**
```python
import random

numero_secreto = random.randint(1, 100)
intentos = 0
max_intentos = 7

print("🎮 Adivina el número entre 1 y 100")
print(f"Tienes {max_intentos} intentos.")

while intentos < max_intentos:
    try:
        guess = int(input(f"\nIntento {intentos+1}/{max_intentos}: "))
        intentos += 1

        if guess == numero_secreto:
            print(f"🏆 ¡Correcto! Lo adivinaste en {intentos} intentos.")
            break
        elif guess < numero_secreto:
            print("📈 El número es mayor.")
        else:
            print("📉 El número es menor.")
    except ValueError:
        print("⚠️  Ingresa un número válido.")
else:
    print(f"😔 Se acabaron los intentos. El número era {numero_secreto}.")
```

---

### 📝 Entregable Semana 4

Sube a GitHub:
- [ ] `02_funciones.py` con el mini proyecto de calculadora funcionando
- [ ] `02_ejercicios.ipynb` con los 2 ejercicios resueltos
- [ ] Agrega comentarios en cada sección explicando el código

---

## ✅ Checklist de finalización — Módulo 2

Antes de pasar al Módulo 3, verifica que puedes:

- [ ] Crear y usar variables de diferentes tipos
- [ ] Definir y llamar funciones con parámetros y return
- [ ] Usar f-strings para formatear texto
- [ ] Crear y recorrer listas con bucles for
- [ ] Usar diccionarios para almacenar información estructurada
- [ ] Escribir condicionales if / elif / else
- [ ] Manejar errores con try / except
- [ ] Haber subido tus ejercicios a GitHub

---

## 📚 Recursos adicionales

### Para practicar
- [exercism.org/tracks/python](https://exercism.org/tracks/python) — Ejercicios de Python con mentores
- [codewars.com](https://codewars.com) — Retos de programación por niveles
- [replit.com](https://replit.com) — Editor online para practicar sin instalar nada

### Videos recomendados
- "Python para principiantes en español" — Mouredev (YouTube)
- "Aprende Python en 1 hora" — Fazt (YouTube)

### Documentación oficial
- [docs.python.org/es](https://docs.python.org/es/) — Python en español

---

*Módulo 2 v1.0 · Plan Junior IA · Academia Neuro IA · TES-LA PRO*
