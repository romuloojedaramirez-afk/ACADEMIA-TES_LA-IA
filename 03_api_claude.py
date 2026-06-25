# ============================================================
# Plan Junior IA — Academia Neuro IA · TES-LA PRO
# Módulo 3 — APIs de IA: Claude y GPT
# Archivo: 03_api_claude.py
# Semanas 5–6
# ============================================================
# Antes de ejecutar:
#   1. pip install anthropic python-dotenv
#   2. Crea un archivo .env con: ANTHROPIC_API_KEY=tu_clave
#   3. Obtén tu clave en: https://console.anthropic.com
# ============================================================

import os
from dotenv import load_dotenv
import anthropic

# --- Cargar variables de entorno ---
load_dotenv()
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

if not ANTHROPIC_API_KEY:
    print("❌ Error: no se encontró ANTHROPIC_API_KEY en el archivo .env")
    print("   Crea un archivo .env con: ANTHROPIC_API_KEY=tu_clave_aqui")
    exit()

# --- Crear cliente de Anthropic ---
client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)


# ============================================================
# PARTE 1 — Primera llamada a Claude (lo más simple posible)
# ============================================================

def primera_llamada():
    """
    La forma más básica de hablarle a Claude.
    Envía un mensaje y recibe una respuesta.
    """
    print("\n" + "="*50)
    print("  PARTE 1 — Primera llamada a Claude")
    print("="*50)

    respuesta = client.messages.create(
        model="claude-opus-4-6",       # modelo a usar
        max_tokens=500,                 # máximo de palabras en la respuesta
        messages=[
            {
                "role": "user",
                "content": "Hola Claude, soy un estudiante de 14 años aprendiendo a programar. Preséntate en 3 oraciones."
            }
        ]
    )

    # Extraer el texto de la respuesta
    texto = respuesta.content[0].text
    print(f"\n🤖 Claude dice:\n{texto}")

    # Ver información sobre el uso de tokens
    print(f"\n📊 Tokens usados: {respuesta.usage.input_tokens} entrada | {respuesta.usage.output_tokens} salida")


# ============================================================
# PARTE 2 — Claude con personalidad (system prompt)
# ============================================================

def claude_con_personalidad():
    """
    El 'system prompt' le da a Claude una personalidad
    o rol específico antes de la conversación.
    """
    print("\n" + "="*50)
    print("  PARTE 2 — Claude con personalidad")
    print("="*50)

    system_prompt = """
    Eres TurboBot, un asistente de programación para jóvenes de 13 a 17 años.
    Tu personalidad es:
    - Entusiasta y motivador
    - Explicas las cosas con ejemplos simples y divertidos
    - Usas emojis con moderación
    - Siempre terminas con una pregunta para seguir aprendiendo
    - Hablas en español peruano informal pero respetuoso
    """

    pregunta = input("\n💬 Pregúntale algo a TurboBot: ")

    respuesta = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=600,
        system=system_prompt,
        messages=[
            {
                "role": "user",
                "content": pregunta
            }
        ]
    )

    print(f"\n🤖 TurboBot dice:\n{respuesta.content[0].text}")


# ============================================================
# PARTE 3 — Chatbot con historial de conversación
# ============================================================

def chatbot_con_historial():
    """
    Un chatbot que recuerda lo que se dijo antes.
    Guardamos el historial y lo enviamos en cada llamada.
    """
    print("\n" + "="*50)
    print("  PARTE 3 — Chatbot con historial")
    print("  (escribe 'salir' para terminar)")
    print("="*50)

    system_prompt = """
    Eres Aria, una asistente de IA amigable creada por estudiantes del
    Plan Junior IA de la Academia Neuro IA. Ayudas a jóvenes a aprender
    sobre inteligencia artificial y programación. Eres paciente, clara
    y muy motivadora. Recuerdas todo lo que se ha dicho en la conversación.
    """

    historial = []  # guardamos los mensajes aquí

    print("\n🤖 Aria: ¡Hola! Soy Aria, tu asistente de IA. ¿En qué puedo ayudarte hoy?\n")

    while True:
        # Leer mensaje del usuario
        mensaje_usuario = input("👤 Tú: ").strip()

        if mensaje_usuario.lower() in ["salir", "exit", "bye", "chau"]:
            print("\n🤖 Aria: ¡Hasta luego! Fue un placer aprender contigo. 🚀")
            break

        if not mensaje_usuario:
            continue

        # Agregar mensaje del usuario al historial
        historial.append({
            "role": "user",
            "content": mensaje_usuario
        })

        # Llamar a Claude con todo el historial
        respuesta = client.messages.create(
            model="claude-opus-4-6",
            max_tokens=800,
            system=system_prompt,
            messages=historial
        )

        # Extraer respuesta de Claude
        respuesta_claude = respuesta.content[0].text

        # Agregar respuesta de Claude al historial
        historial.append({
            "role": "assistant",
            "content": respuesta_claude
        })

        print(f"\n🤖 Aria: {respuesta_claude}\n")

    print(f"\n📊 Resumen: {len(historial)//2} turnos de conversación.")


# ============================================================
# PARTE 4 — Generador de texto con parámetros
# ============================================================

def generador_creativo():
    """
    Usa Claude para generar texto creativo con parámetros
    que el usuario puede personalizar.
    """
    print("\n" + "="*50)
    print("  PARTE 4 — Generador creativo con Claude")
    print("="*50)

    print("\nVamos a generar una historia corta con IA.")
    personaje = input("  👤 Personaje principal: ")
    lugar     = input("  🌍 Lugar donde ocurre: ")
    problema  = input("  ⚠️  Problema que debe resolver: ")
    estilo    = input("  🎨 Estilo (aventura/comedia/misterio): ")

    prompt = f"""
    Escribe una historia corta (150-200 palabras) con estas características:
    - Personaje principal: {personaje}
    - Lugar: {lugar}
    - Problema a resolver: {problema}
    - Estilo: {estilo}
    - La historia debe tener inicio, nudo y desenlace.
    - Termina con una moraleja de una sola oración.
    """

    print("\n⏳ Generando historia...")

    respuesta = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=600,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    historia = respuesta.content[0].text
    print(f"\n📖 Tu historia generada por IA:\n")
    print("-" * 40)
    print(historia)
    print("-" * 40)

    # Guardar en archivo
    guardar = input("\n¿Guardar la historia en un archivo? (s/n): ")
    if guardar.lower() == "s":
        nombre_archivo = f"historia_{personaje.replace(' ', '_').lower()}.txt"
        with open(nombre_archivo, "w", encoding="utf-8") as f:
            f.write(f"Historia generada por IA — Plan Junior IA\n")
            f.write("="*40 + "\n")
            f.write(historia)
        print(f"✅ Historia guardada en: {nombre_archivo}")


# ============================================================
# PARTE 5 — Analizador de texto con Claude
# ============================================================

def analizador_de_texto():
    """
    Usa Claude para analizar un texto: resumen, sentimiento,
    palabras clave y preguntas de comprensión.
    """
    print("\n" + "="*50)
    print("  PARTE 5 — Analizador de texto con IA")
    print("="*50)

    print("\nPega o escribe un texto para analizar.")
    print("(Escribe FIN en una línea nueva para terminar)\n")

    lineas = []
    while True:
        linea = input()
        if linea.strip().upper() == "FIN":
            break
        lineas.append(linea)

    texto = "\n".join(lineas)

    if not texto.strip():
        print("⚠️  No ingresaste texto.")
        return

    prompt = f"""
    Analiza el siguiente texto y responde en formato estructurado:

    TEXTO:
    {texto}

    Proporciona:
    1. RESUMEN: Un resumen en 2 oraciones.
    2. SENTIMIENTO: ¿El texto es positivo, negativo o neutro? ¿Por qué?
    3. PALABRAS CLAVE: Las 5 palabras más importantes.
    4. PREGUNTAS: 3 preguntas de comprensión sobre el texto.
    5. NIVEL: ¿Para qué nivel educativo está escrito este texto?
    """

    print("\n⏳ Analizando con Claude...")

    respuesta = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=800,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    print(f"\n📊 Análisis del texto:\n")
    print(respuesta.content[0].text)


# ============================================================
# MENÚ PRINCIPAL
# ============================================================

def menu_principal():
    opciones = {
        "1": ("Primera llamada a Claude",        primera_llamada),
        "2": ("Claude con personalidad",          claude_con_personalidad),
        "3": ("Chatbot con historial (Aria)",     chatbot_con_historial),
        "4": ("Generador de historias creativas", generador_creativo),
        "5": ("Analizador de texto",              analizador_de_texto),
        "0": ("Salir",                            None),
    }

    while True:
        print("\n" + "="*50)
        print("  🤖 MÓDULO 3 — APIs de IA con Claude")
        print("     Plan Junior IA · Academia Neuro IA")
        print("="*50)
        for clave, (nombre, _) in opciones.items():
            print(f"  {clave}. {nombre}")
        print("="*50)

        eleccion = input("  Elige una opción: ").strip()

        if eleccion == "0":
            print("\n¡Hasta luego! Sigue programando. 🚀\n")
            break
        elif eleccion in opciones:
            _, funcion = opciones[eleccion]
            try:
                funcion()
            except anthropic.APIConnectionError:
                print("❌ Error de conexión. Verifica tu internet.")
            except anthropic.AuthenticationError:
                print("❌ API key inválida. Verifica tu archivo .env")
            except anthropic.RateLimitError:
                print("❌ Límite de uso alcanzado. Espera un momento.")
            except Exception as e:
                print(f"❌ Error inesperado: {e}")
        else:
            print("⚠️  Opción no válida. Elige un número del menú.")


# ============================================================
# PUNTO DE ENTRADA
# ============================================================

if __name__ == "__main__":
    print("\n🚀 Iniciando Módulo 3 — APIs de IA con Claude")
    print(f"   API Key cargada: {'✅ OK' if ANTHROPIC_API_KEY else '❌ No encontrada'}")
    menu_principal()
