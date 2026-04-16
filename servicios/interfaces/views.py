from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from ..application.use_cases import ObtenerPreciosTelas, CrearPrecioTela, ObtenerServiciosCostura, CrearServicioCostura
from .serializers import TelaSerializer, ServicioCosturaSerializer

class PreciosTelasView(APIView):
    def get(self, request):
        use_case = ObtenerPreciosTelas()
        telas = use_case.execute()
        serializer = TelaSerializer(telas, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        use_case = CrearPrecioTela()
        # Validamos los datos con el serializer
        serializer = TelaSerializer(data=request.data)
        if serializer.is_valid():
            nueva_tela = use_case.execute(serializer.validated_data)
            # Retornamos el objeto creado formateado
            return Response(TelaSerializer(nueva_tela).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ServiciosCosturaView(APIView):
    def get(self, request):
        use_case = ObtenerServiciosCostura()
        servicios = use_case.execute()
        serializer = ServicioCosturaSerializer(servicios, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        use_case = CrearServicioCostura()
        serializer = ServicioCosturaSerializer(data=request.data)
        if serializer.is_valid():
            nuevo_servicio = use_case.execute(serializer.validated_data)
            return Response(ServicioCosturaSerializer(nuevo_servicio).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)