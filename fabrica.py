import asyncio
import random

from pymodbus.datastore import (
    ModbusDeviceContext,
    ModbusServerContext,
    ModbusSparseDataBlock,
)

from pymodbus.server import StartAsyncTcpServer
from catalogo import criar_tabela, registrar_evento

FC_HOLDING = 3 # código de função dos holding registers
CHANCE_TRAVAR = 0.05  # 5% de chance por segundo de a esteira travar
DURACAO_TRAVADA = 5  # segundos que a esteira fica travada

async def simular_linha(contexto):
    """A cada segundo, a fábrica 'vive': a temperatura oscila e as peças saem."""
    dispositivo = contexto[1]
    segundos_travada = 0  # 0 = esteira funcionando normalmente

    while True:
        temp, setpoint, pecas, esteira = dispositivo.getValues(FC_HOLDING, 0, count=4)
        temp = setpoint + random.randint(-3, 3)

        if segundos_travada == 0 and esteira == 1 and random.random() < CHANCE_TRAVAR:
            segundos_travada = DURACAO_TRAVADA
            registrar_evento("fabrica", "falha", "aviso", "Esteira travada: produção parou")

        estado = "TRAVADA" if segundos_travada > 0 else "ok"

        if segundos_travada > 0:
            segundos_travada -= 1
            if segundos_travada == 0:
                registrar_evento("fabrica", "operacao", "info", "Esteira destravada: produção voltou")
        elif esteira == 1:
            pecas += 1      

        dispositivo.setValues(FC_HOLDING, 0, [temp, setpoint, pecas, esteira])
        
        print(f"[fábrica] temp={temp}°C setpoint={setpoint}°C peças={pecas} esteira={esteira} estado={estado}")
        await asyncio.sleep(1)


async def main():

    criar_tabela()
    registrar_evento("fabrica", "operacao", "info", "Fábrica iniciada")


    # o bloco começa em 1: o endereço 0 do protocolo cai aqui
    registradores = ModbusSparseDataBlock({1: [180, 180, 0, 1]})  # último 0 = esteira desligada
    dispositivo = ModbusDeviceContext(hr=registradores)
    contexto = ModbusServerContext(devices=dispositivo, single=True)

    asyncio.create_task(simular_linha(contexto))
    print("Mini-fábrica no ar em 127.0.0.1:5020")
    await StartAsyncTcpServer(context=contexto, address=("127.0.0.1", 5020))


if __name__ == "__main__":
    asyncio.run(main())