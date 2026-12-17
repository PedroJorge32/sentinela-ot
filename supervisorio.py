"""Supervisório: cliente Modbus TCP que lê a mini-fábrica."""
import time

from pymodbus.client import ModbusTcpClient

cliente = ModbusTcpClient("127.0.0.1", port=5020)
cliente.connect()


for _ in range(5):
    resposta = cliente.read_holding_registers(0, count=4, device_id=1)
    if resposta.isError():
        print("Erro na leitura:", resposta)
    else:
        temp, setpoint, pecas, esteira = resposta.registers
        print(f"[supervisório] temp={temp}°C setpoint={setpoint}°C peças={pecas} esteira={esteira}")
    time.sleep(1)


cliente.close()