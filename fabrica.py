import asyncio
import random

from pymodbus.datastore import (
    ModbusDeviceContext,
    ModbusServerContext,
    ModbusSparseDataBlock,
)

from pymodbus.server import StartAsyncTcpServer

FC_HOLDING = 3 # código de função dos holding registers


async def simular_linha(contexto):
    """A cada segundo, a fábrica 'vive': a temperatura oscila e as peças saem."""
    dispositivo = contexto[1]
    while True:
        temp, setpoint, pecas, esteira = dispositivo.getValues(FC_HOLDING, 0, count=4)
        temp = setpoint + random.randint(-3, 3)
        if esteira == 1:
            pecas += 1
        dispositivo.setValues(FC_HOLDING, 0, [temp, setpoint, pecas, esteira])
        print(f"[fábrica] temp={temp}°C setpoint={setpoint}°C peças={pecas} esteira={esteira}")
        await asyncio.sleep(1)


async def main():
    # o bloco começa em 1: o endereço 0 do protocolo cai aqui
    registradores = ModbusSparseDataBlock({1: [180, 180, 0, 1]})  # último 0 = esteira desligada
    dispositivo = ModbusDeviceContext(hr=registradores)
    contexto = ModbusServerContext(devices=dispositivo, single=True)

    asyncio.create_task(simular_linha(contexto))
    print("Mini-fábrica no ar em 127.0.0.1:5020")
    await StartAsyncTcpServer(context=contexto, address=("127.0.0.1", 5020))


if __name__ == "__main__":
    asyncio.run(main())