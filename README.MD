# Sentinela OT

Laboratório de cibersegurança industrial: uma mini-fábrica simulada que fala Modbus TCP,
um supervisório que lê os dados e, nas próximas etapas, um sensor que detecta ataques
e uma IA que os explica.

## Mapa de registradores (holding registers)
| Endereço | Significado |
|---|---|
| 0 | temperatura do forno (°C) |
| 1 | setpoint (°C) |
| 2 | contador de peças |
| 3 | esteira (1 = ligada, 0 = desligada) |

## Como rodar
    pip install -r requirements.txt
    python fabrica.py        # terminal 1
    python supervisorio.py   # terminal 2

## Problema que resolvi
No pymodbus 3.11, o endereço 0 do protocolo corresponde à posição 1 do bloco de dados.
Com o bloco começando em 0, o servidor respondia com exception_code 2 (endereço inválido).