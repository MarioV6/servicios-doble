from ..infrastructure.repositories import ExternalServiceRepository

class ObtenerPreciosTelas:
    def execute(self):
        return ExternalServiceRepository.fetch_fabric_prices()

class CrearPrecioTela:
    def execute(self, data):
        return ExternalServiceRepository.add_fabric_price(data)

class ObtenerServiciosCostura:
    def execute(self):
        return ExternalServiceRepository.fetch_sewing_services()

class CrearServicioCostura:
    def execute(self, data):
        return ExternalServiceRepository.add_sewing_service(data)