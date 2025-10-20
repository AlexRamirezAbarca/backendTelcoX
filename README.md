# TelcoX - Backend de Plataforma de Auto-Gestión

## Descripción
Este proyecto implementa un **backend simulado** para la plataforma de auto-gestión de TelcoX. Permite visualizar el consumo de datos y minutos de un cliente en tiempo real, junto con su saldo, usando datos simulados de un sistema BSS ficticio.

El backend está desarrollado en **Python 3.14 + Flask** y dockerizado para facilitar su despliegue.

---

## Estructura del Proyecto

backend/
├─ app.py # Archivo principal de Flask
├─ requirements.txt # Dependencias del proyecto
├─ api/
│ └─ routes.py # Endpoints de la API
├─ services/
│ └─ mock_bss.py # Simulación de datos del cliente
├─ tests/
│ └─ test_mock_bss.py # Pruebas unitarias
└─ Dockerfile # Dockerfile para contenerización


---

## Endpoints

### `GET /api/customer`
Obtiene la información simulada del cliente:

**Respuesta ejemplo:**
```json
{
  "code": 200,
  "message": "Datos obtenidos correctamente",
  "data": {
    "customerName": "Alex Ramirez",
    "balance": 69.76,
    "dataUsed": 6.9,
    "dataLimit": 10,
    "minutesUsed": 120,
    "minutesLimit": 300,
    "lastUpdated": "2025-10-20T07:24:10.123456"
  }
}

Instalación Local

Clonar el repositorio:

git clone <URL_DEL_REPOSITORIO>
cd prueba-telcoX/backend


Crear y activar el entorno virtual:

python -m venv venv
venv\Scripts\activate    # Windows
source venv/bin/activate # Linux/macOS


Instalar dependencias:

pip install -r requirements.txt


Ejecutar el backend:

python app.py


Se expondrá en http://localhost:5000.

Dockerización

Construir la imagen:

docker build -t telcox-backend .


Ejecutar el contenedor:

docker run -p 5000:5000 telcox-backend


Verificar que la API está corriendo:

http://localhost:5000/api/customer

Pruebas Unitarias

Se incluyen pruebas para:

La función get_customer_data (estructura de datos y valores aleatorios dentro de límites)

El endpoint /api/customer

Ejecutar las pruebas:

pytest backend/tests/

Mejora y Escalabilidad

Actualmente los datos son simulados con valores aleatorios.

En producción se integraría con un BSS real o base de datos MySQL.

Se recomienda agregar autenticación, logging y manejo de errores más robusto.

Autor

Alex Ramirez - [Tu GitHub/LinkedIn]
