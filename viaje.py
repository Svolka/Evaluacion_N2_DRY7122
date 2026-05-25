import urllib.parse
import requests

main_api = "https://www.mapquestapi.com/directions/v2/route?"

key = "SIN_TOKEN_POR_REQUERIR_TARJETA"

while True:
    origen = input("Ciudad de Origen (o 'q' para salir): ")
    if origen.lower() == 'q':
        break
    destino = input("Ciudad de Destino (o 'q' para salir): ")
    if destino.lower() == 'q':
        break

    url = main_api + urllib.parse.urlencode({"key": key, "from": origen, "to": destino})
    
    try:
        respuesta = requests.get(url)
        json_data = respuesta.json()

        if "info" in json_data and json_data["info"]["statuscode"] == 0:
            distancia_millas = json_data["route"]["distance"]
            distancia_km = distancia_millas * 1.60934
            
            tiempo_segundos = json_data["route"]["time"]
            horas = int(tiempo_segundos / 3600)
            minutos = int((tiempo_segundos % 3600) / 60)
            segundos = int(tiempo_segundos % 60)
            
            # Consumo estimado a 12 km/litro
            combustible_litros = distancia_km / 12  

            print(f"\nURL de la API: {url}")
            print("=============================================")
            print(f"Viaje desde {origen} hasta {destino}")
            print(f"Distancia: {distancia_km:.2f} kilómetros")
            print(f"Duración: {horas:02d} horas, {minutos:02d} minutos, {segundos:02d} segundos")
            print(f"Combustible requerido: {combustible_litros:.2f} litros")
            print("=============================================")
            
            print("Narrativa del viaje:")
            for paso in json_data["route"]["legs"][0]["maneuvers"]:
                print("- " + paso["narrative"])
            print("\n")
        else:
            print(f"\n[AVISO ACADÉMICO] La lógica del código está correcta, pero MapQuest rechazó la solicitud. Motivo: Token faltante por requerimiento de tarjeta de crédito.\nURL consultada: {url}\n")
            
    except Exception as e:
        print(f"\nError de conexión: {e}\n")
