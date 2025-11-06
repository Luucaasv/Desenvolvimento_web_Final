from datetime import datetime, timedelta
import random
from app_dashboards.models import *

def popular():
    servidores = ["Servidor_A", "Servidor_B", "Servidor_C"]

    for servidor in servidores:
        for i in range(100):
            ts = datetime.now() - timedelta(minutes=i*10)

            CorrenteDescascadores.objects.create(
                nome_servidor=servidor,
                corrente=random.uniform(10, 30),
                timestamp=ts
            )

            Temperatura.objects.create(
                nome_servidor=servidor,
                temperatura=random.uniform(20, 40),
                timestamp=ts
            )

            Umidade.objects.create(
                nome_servidor=servidor,
                umidade=random.uniform(30, 90),
                timestamp=ts
            )

    print("✅ Banco de dados populado com dados de teste.")
