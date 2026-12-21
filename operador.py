"""script que muda o setpoint para 250"""
import time

from pymodbus.client import ModbusTcpClient

cliente = ModbusTcpClient("127.0.0.1", port=5020)
cliente.connect()


newset = cliente.write_register(1, 250, device_id=1)

if newset.isError():
    print("Erro na escrita:", newset)
else: 
    print("Setpoint alterado para 250°C")


cliente.close()