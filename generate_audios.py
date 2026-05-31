import edge_tts
import asyncio

# Scripts de las tres llamadas
SCRIPTS = {
    "audio1_cita_normal.mp3": [
        ("agente", "Buenas tardes, le habla María González de admisiones. ¿Con quién tengo el gusto?"),
        ("paciente", "Buenas tardes, me llamo Sandra Ruiz."),
        ("agente", "Con mucho gusto Sandra. ¿En qué le puedo colaborar?"),
        ("paciente", "Mire, es que llevo como tres días con gripa, tengo la nariz tapada, un poquito de fiebre, como 37.5, y dolor de cabeza."),
        ("agente", "Entiendo Sandra. ¿Ha tomado algo para la fiebre?"),
        ("paciente", "Sí, acetaminofén cada ocho horas y me ha bajado, pero vuelve y sube."),
        ("agente", "¿Tiene dificultad para respirar o dolor en el pecho?"),
        ("paciente", "No, para nada, solo la gripa normal."),
        ("agente", "Perfecto Sandra. Vamos a agendar una cita médica general. ¿Puede asistir mañana en la mañana?"),
        ("paciente", "Sí, sin problema."),
        ("agente", "Listo, le agendo para mañana a las 9 de la mañana con el doctor Pérez. ¿Alguna alergia a medicamentos?"),
        ("paciente", "No, ninguna."),
        ("agente", "Perfecto. Recuerde traer su documento de identidad y carné. Que se mejore pronto."),
        ("paciente", "Muchas gracias.")
    ],

    "audio2_urgencias.mp3": [
        ("agente", "Buenas tardes, admisiones, le habla María González. ¿Con quién hablo?"),
        ("paciente", "Hola, me llamo Jorge Mendoza."),
        ("agente", "Buenas tardes Jorge. ¿En qué le puedo ayudar?"),
        ("paciente", "Doctora, es que llevo como dos horas con un dolor en el pecho, no muy fuerte pero ahí molestando, y me ha dado como sudoración fría."),
        ("agente", "Jorge, ¿el dolor se le pasa hacia el brazo izquierdo o hacia la quijada?"),
        ("paciente", "Pues sí, un poquito hacia el brazo izquierdo me ha jalado el dolor."),
        ("agente", "¿Tiene dificultad para respirar?"),
        ("paciente", "Poquita, como que me falta el aire a veces."),
        ("agente", "Jorge, ¿está solo en este momento?"),
        ("paciente", "No, estoy con mi esposa."),
        ("agente", "Escúcheme bien. Por los síntomas que me describe necesita ir a urgencias ahora mismo. No maneje usted, que su esposa lo lleve."),
        ("paciente", "¿Tan grave es?"),
        ("agente", "Es mejor prevenir Jorge. Esos síntomas necesitan evaluación inmediata. Diríjase a urgencias ya."),
        ("paciente", "Sí, sí vamos para allá. Gracias."),
        ("agente", "Con mucho gusto. Si en el camino se siente peor llame al 123. Vaya pronto.")
    ],

    "audio3_emergencia.mp3": [
        ("agente", "Admisiones buenas noches, habla María González. ¿Con quién hablo?"),
        ("familiar", "Buenas noches, mire es que llamo muy asustada, soy Lucía Torres, llamo por mi papá."),
        ("agente", "Dígame Lucía, ¿qué está pasando con su papá?"),
        ("familiar", "Es que hace como veinte minutos de repente se le torció la boca, tiene la mitad de la cara caída, no puede hablar bien, y el brazo derecho no lo puede levantar."),
        ("agente", "Lucía escúcheme, ¿cuántos años tiene su papá?"),
        ("familiar", "61 años."),
        ("agente", "¿Está consciente, la reconoce?"),
        ("familiar", "Sí me mira pero no puede hablar, está muy asustado."),
        ("agente", "Lucía, esto es una emergencia. Llame al 123 ahora mismo, no lo mueva, no le dé nada de comer ni tomar."),
        ("familiar", "Dios mío, ¿qué tiene?"),
        ("agente", "Necesita atención de emergencias inmediatamente. Llame al 123 ya mientras yo quedo en línea con usted."),
        ("familiar", "Okay, estoy llamando, ay Dios mío."),
        ("agente", "Tranquila Lucía, está haciendo lo correcto. El 123 va a llegar rápido.")
    ]
}

# Voice maps por audio
VOICE_MAPS = {
    "audio1_cita_normal.mp3": {
        "agente": "es-CO-SalomeNeural",
        "paciente": "es-CO-GonzaloNeural"
    },
    "audio2_urgencias.mp3": {
        "agente": "es-CO-SalomeNeural",
        "paciente": "es-CO-GonzaloNeural"
    },
    "audio3_emergencia.mp3": {
        "agente": "es-CO-SalomeNeural",
        "familiar": "es-ES-ElviraNeural"
    }
}

async def generate_line(text, voice):
    """
    Genera audio para una línea de texto usando edge-tts
    """
    communicate = edge_tts.Communicate(text, voice)
    audio_bytes = b""
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio_bytes += chunk["data"]
    return audio_bytes

async def generate_medical_call(script, output_file, voice_map):
    """
    Genera un audio completo de una llamada médica
    """
    print(f"\n🎙️  Generando: {output_file}")
    all_audio = b""

    for i, (role, text) in enumerate(script, 1):
        print(f"  Generando línea {i}/{len(script)}: {text[:50]}...")

        # Seleccionar voz según el rol
        voice = voice_map.get(role, "es-CO-SalomeNeural")

        # Generar audio
        audio = await generate_line(text, voice)
        all_audio += audio

        # Pausa de 500ms entre líneas (silencio en bytes)
        all_audio += b"\x00" * 8000

    # Guardar archivo
    with open(output_file, "wb") as f:
        f.write(all_audio)

    print(f"  ✅ Guardado: {output_file}\n")

async def main():
    """
    Función principal que genera todos los audios
    """
    print("=" * 60)
    print("GENERADOR DE AUDIOS DE LLAMADAS MÉDICAS - edge-tts")
    print("=" * 60)

    # Generar todos los audios de forma secuencial
    for output_file, script in SCRIPTS.items():
        voice_map = VOICE_MAPS[output_file]
        await generate_medical_call(script, output_file, voice_map)

    print("=" * 60)
    print("✨ ¡Todos los audios han sido generados exitosamente!")
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(main())
