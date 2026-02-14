import random
from collections import Counter

def predecir_ruleta():
    print("""
    ************************************************
    * PREDICCIÓN INTELIGENTE DE RULETA *
    ************************************************
    Instrucciones:
    - Ingresa los últimos 3 tiros en formato: NÚMEROCOLORDOCENA
    - Ejemplos: 7r1f, 13n2f, 00n3f
    - Color: 'r' (rojo) o 'n' (negro)
    - Docena: '1f' (1-12), '2f' (13-24), '3f' (25-36)
    """)

    # Validación de inputs (omitida por brevedad, misma que antes)
    ultimos_tiros = []
    for i in range(3):
        while True:
            tiro = input(f"Tiro {i+1}: ").strip().lower()
            # ... (código de validación anterior)
            ultimos_tiros.append(tiro)
            break

    # Análisis avanzado de patrones
    colores = [tiro[-2] for tiro in ultimos_tiros]
    docenas = [tiro[-2:] for tiro in ultimos_tiros]
    numeros = [int(tiro[:-2]) if tiro[:-2].isdigit() else 0 for tiro in ultimos_tiros]

    # 1. Predicción de COLOR con aleatoriedad controlada
    conteo_colores = Counter(colores)
    prob_rojo = 0.5 + (conteo_colores['n'] - conteo_colores['r']) * 0.2
    pred_color = 'r' if random.random() < prob_rojo else 'n'

    # 2. Predicción de DOCENA con memoria a corto plazo
    ultimas_docenas = docenas[-2:]  # Solo mira las 2 últimas
    if len(set(ultimas_docenas)) == 1:  # Si se repite
        # Elige una docena diferente
        docena_order = ['1f', '2f', '3f']
        current_idx = docena_order.index(ultimas_docenas[0])
        pred_docena = docena_order[(current_idx + random.randint(1, 2)) % 3]
    else:
        # Basado en frecuencia relativa
        freq = Counter(docenas)
        pred_docena = max(freq.keys(), key=lambda k: (freq[k], random.random()))

    # 3. Predicción PAR/IMPAR con ajuste dinámico
    pares = sum(1 for n in numeros if n % 2 == 0 and n != 0)
    prob_par = 0.5 - (pares - 1.5) * 0.2
    pred_paridad = 'par' if random.random() < prob_par else 'impar'

    # Mostrar resultados
    print("\n🔮 PREDICCIÓN AVANZADA:")
    print(f"• Color probable: {'ROJO' if pred_color == 'r' else 'NEGRO'} ({(prob_rojo if pred_color == 'r' else 1-prob_rojo)*100:.1f}% de confianza)")
    print(f"• Docena sugerida: {pred_docena} ({'1-12' if pred_docena == '1f' else '13-24' if pred_docena == '2f' else '25-36'})")
    print(f"• Paridad: {pred_paridad.upper()} ({(prob_par if pred_paridad == 'par' else 1-prob_par)*100:.1f}% de confianza)")

    # Generar sugerencias inteligentes
    print("\n🎯 RECOMENDACIONES:")
    rojos = {1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27, 30, 32, 34, 36}
    sugerencias = []
    
    for num in range(1, 37):
        in_docena = (1 <= num <= 12 and pred_docena == '1f') or \
                   (13 <= num <= 24 and pred_docena == '2f') or \
                   (25 <= num <= 36 and pred_docena == '3f')
        color_ok = (pred_color == 'r' and num in rojos) or (pred_color == 'n' and num not in rojos)
        paridad_ok = (pred_paridad == 'par' and num % 2 == 0) or (pred_paridad == 'impar' and num % 2 != 0)
        
        if in_docena and color_ok and paridad_ok:
            sugerencias.append(num)
    
    if sugerencias:
        print(f"- Números ideales ({len(sugerencias)}):")
        print("  " + ", ".join(map(str, sugerencias[:10])) + ("..." if len(sugerencias) > 10 else ""))
    else:
        print("- No hay números que cumplan todos los criterios. Recomendamos:")
        print(f"  • Jugar solo al {'ROJO' if pred_color == 'r' else 'NEGRO'}")
        print(f"  • O a la docena {pred_docena}")

if __name__ == "__main__":
    predecir_ruleta()
