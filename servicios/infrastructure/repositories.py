from ..domain.entities import Tela, ServicioCostura

class ExternalServiceRepository:
    # Listas estáticas para simular persistencia en memoria
    _telas = [
        Tela(1, "Algodón Premium", 15.5, "USD", True),
        Tela(2, "Lino Orgánico", 22.0, "USD", True),
    ]
    
    _servicios = [
        ServicioCostura(1, "Dobladillo de Pantalón", "Ajuste rápido", 10.0, "1 hora"),
    ]

    @classmethod
    def fetch_fabric_prices(cls):
        return cls._telas

    @classmethod
    def add_fabric_price(cls, data):
        # Simulamos la asignación de un ID y el guardado
        nueva_tela = Tela(
            id=len(cls._telas) + 1,
            nombre=data['nombre'],
            precio_por_metro=data['precio_por_metro'],
            moneda=data.get('moneda', 'USD'),
            disponibilidad=data.get('disponibilidad', True)
        )
        cls._telas.append(nueva_tela)
        return nueva_tela

    @classmethod
    def fetch_sewing_services(cls):
        return cls._servicios

    @classmethod
    def add_sewing_service(cls, data):
        nuevo_servicio = ServicioCostura(
            id=len(cls._servicios) + 1,
            nombre=data['nombre'],
            descripcion=data['descripcion'],
            precio_base=data['precio_base'],
            tiempo_estimado=data['tiempo_estimado']
        )
        cls._servicios.append(nuevo_servicio)
        return nuevo_servicio