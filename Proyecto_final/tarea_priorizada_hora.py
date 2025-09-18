import time
from datetime import datetime, timedelta

ahora = datetime.now()
fecha_fin = ahora + timedelta(minutes=10)

while True:
    ahora = datetime.now()
    diferencia = fecha_fin - ahora

    if diferencia.total_seconds() <= 0:
        print("\n¡Tiempo terminado!")
        break

    minutos, segundos = divmod(diferencia.seconds, 60)

    print(f"Cuenta regresiva: {minutos:02d}m {segundos:02d}s", end="\r")
    time.sleep(1)
