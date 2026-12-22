class OverheatingError(Exception):
    def __init__(self, mensaje, codigo):
        self.mensaje = mensaje
        self.codigo = codigo


class TemperaturaCPU:
    def __init__(self, modelo, temperatura):
        self.modelo = modelo
        self.temperatura = temperatura

    def check_cpu_temperature(self, temperatura):
        if temperatura >= 100:
            raise OverheatingError(
                "Error en la CPU, reinicio forzoso iniciado", 405)
        elif temperatura > 75:
            print("Advertencia se recomienda apagar la CPU de manera inmediata")
        else:
            print("Temperatura estable")


try:
    tempetura_actual = TemperaturaCPU("Intel", 30)
    tempetura_actual.check_cpu_temperature(100)
except OverheatingError as e:
    print(e)
