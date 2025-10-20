import pytest
from services.mock_bss import get_customer_data
from datetime import datetime

# -----------------------------
# Tests para la función mock
# -----------------------------
def test_get_customer_data_structure():
    response = get_customer_data()
    
    # La respuesta debe tener code, message y data
    assert 'code' in response
    assert 'message' in response
    assert 'data' in response

    data = response['data']

    # Campos obligatorios dentro de data
    assert 'customerName' in data
    assert 'balance' in data
    assert 'dataUsed' in data
    assert 'dataLimit' in data
    assert 'minutesUsed' in data
    assert 'minutesLimit' in data
    assert 'lastUpdated' in data

    # Valores lógicos
    assert data['customerName'] == "Alex Ramirez"
    assert data['balance'] >= 0
    assert 0 <= data['dataUsed'] <= data['dataLimit']
    assert 0 <= data['minutesUsed'] <= data['minutesLimit']

    # lastUpdated es ISO válido
    datetime.fromisoformat(data['lastUpdated'])

def test_random_values_within_limits():
    response1 = get_customer_data()
    response2 = get_customer_data()
    
    data1 = response1['data']
    data2 = response2['data']

    # Verifica que los valores siempre estén dentro de límites
    for data in [data1, data2]:
        assert 0 <= data['dataUsed'] <= data['dataLimit']
        assert 0 <= data['minutesUsed'] <= data['minutesLimit']
