import time				## Libreria para manejar los tiempos 
import bme680			## Libreria para comunicarse con el sensor BME688

## Inicializar el sensor usando la direccion I2C 0x77
sensor = bme680.BME680(i2c_addr=0x77)

## Activa la medicion del sensor de gas, esto permite obtener la resistencia del sensor (en ohms)
sensor.set_gas_status(bme680.ENABLE_GAS_MEAS)
## Configura la temperatura del calentador interno del sensor gas, este permite que el sensor reaccione a los compuestos del aire
sensor.set_gas_heater_temperature(320)		 ## Temperatura en grados centigrados (interna, no ambiental)
## Define cuanto tiempo estara activo el calentador antes de medir
sensor.set_gas_heater_duration(150)			## Duracion en ms
## Perfil de calentamiento clasico
sensor.select_gas_heater_profile(0)

while True:
    if sensor.get_sensor_data():
        print("Temperatura:", sensor.data.temperature, "C")
        print("Humedad:", sensor.data.humidity, "%")
        print("Presion:", sensor.data.pressure, "hPa")
        
        ## Verifica si el calentador del sensor ya esta estable
        if sensor.data.heat_stable:
            print("Gas:", sensor.data.gas_resistance, "ohm")
        else:
            print("Gas: calentando")

        print("-------------------------")

    time.sleep(1)