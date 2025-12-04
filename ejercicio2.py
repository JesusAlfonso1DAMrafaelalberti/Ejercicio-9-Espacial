class CuerpoCeleste:
    def __init__(self, nombre, tipo, sistema, masa, x, y, vx, vy):
        self.nombre = nombre
        self.tipo = tipo
        self.sistema = sistema
        self.masa = masa
        self.x, self.y = x, y
        self.vx, self.vy = vx, vy

    def avanzarTiempo(self):
        self.x += self.vx
        self.y += self.vy

    def __str__(self):
        return f"{self.tipo} {self.nombre} en {self.sistema} pos=({self.x},{self.y})"


class Planeta(CuerpoCeleste):
    def __init__(self, nombre, sistema, masa, x, y, vx, vy, radio, maxSat, atmosfera):
        super().__init__(nombre, "Planeta", sistema, masa, x, y, vx, vy)
        self.radio = radio
        self.maxSat = maxSat
        self.atmosfera = atmosfera


class SateliteNatural(CuerpoCeleste):
    def __init__(self, nombre, sistema, masa, x, y, vx, vy, orbitaDe, distMedia):
        super().__init__(nombre, "SateliteNatural", sistema, masa, x, y, vx, vy)
        self.orbitaDe = orbitaDe
        self.distMedia = distMedia


class Cometa(CuerpoCeleste):
    def __init__(self, nombre, sistema, masa, x, y, vx, vy, periodoOrb, colaVisible):
        super().__init__(nombre, "Cometa", sistema, masa, x, y, vx, vy)
        self.periodoOrb = periodoOrb
        self.colaVisible = colaVisible


# ------------------ Estructuras Artificiales ------------------

class Propulsion:
    def __init__(self, tipoComb, cantidad, empujeMax):
        self.tipoComb = tipoComb
        self.cantidad = cantidad
        self.empujeMax = empujeMax

    def consumir(self, cantidad):
        if self.cantidad >= cantidad:
            self.cantidad -= cantidad
        else:
            self.cantidad = 0

    def hayCombustible(self):
        return self.cantidad > 0


class Comunicaciones:
    def __init__(self, potenciaMax, freqs, operativo=True):
        self.potenciaMax = potenciaMax
        self.freqs = freqs
        self.operativo = operativo

    def enviarMensaje(self, msg):
        if self.operativo:
            print(f"Mensaje enviado: {msg}")
        else:
            print("Sistema de comunicaciones averiado.")


class EstructuraEspacial:
    def __init__(self, idMision, agencia, pais, x, y, vx, vy, estado):
        self.idMision = idMision
        self.agencia = agencia
        self.pais = pais
        self.x, self.y = x, y
        self.vx, self.vy = vx, vy
        self.estado = estado
        self.propulsion = None
        self.comunicaciones = None

    def avanzarTiempo(self):
        self.x += self.vx
        self.y += self.vy


class SateliteArtificial(EstructuraEspacial):
    def __init__(self, idMision, agencia, pais, x, y, vx, vy, estado, orbitaDe, alturaOrb, funcion):
        super().__init__(idMision, agencia, pais, x, y, vx, vy, estado)
        self.orbitaDe = orbitaDe
        self.alturaOrb = alturaOrb
        self.funcion = funcion


class Cohete(EstructuraEspacial):
    def __init__(self, idMision, agencia, pais, x, y, vx, vy, estado, empujeTotal, cargaMax):
        super().__init__(idMision, agencia, pais, x, y, vx, vy, estado)
        self.empujeTotal = empujeTotal
        self.cargaMax = cargaMax
        self.lanzamientos = 0

    def lanzar(self):
        if self.propulsion and self.propulsion.hayCombustible():
            self.lanzamientos += 1
            self.estado = "En lanzamiento"
            self.propulsion.consumir(10)
        else:
            self.estado = "Fuera de servicio"


# ------------------ Agrupaciones ------------------

class SistemaPlanetario:
    def __init__(self, nombre, estrella):
        self.nombre = nombre
        self.estrella = estrella
        self.cuerpos = []

    def addCuerpo(self, cuerpo):
        self.cuerpos.append(cuerpo)


class ConstelacionSat:
    def __init__(self, nombre, tipoOrbita):
        self.nombre = nombre
        self.tipoOrbita = tipoOrbita
        self.satelites = []

    def addSatelite(self, sat):
        self.satelites.append(sat)


# ------------------ Centro de Control ------------------

class CentroControl:
    def __init__(self, nombre, pais, operadores):
        self.nombre = nombre
        self.pais = pais
        self.operadores = operadores
        self.misiones = []

    def asignarMision(self, estructura):
        self.misiones.append(estructura)

    def consultarEstado(self, estructura):
        print(f"Misión {estructura.idMision} estado: {estructura.estado}")
