from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.exceptions import NotFound
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from .models import ItemMaster, PackingList
from .serializers import (
    ItemMasterSerializer,
    PackingListSerializer,
)
from .permissions import (
    WindowsAPIKeyPermission,
    PackingListAPIKeyPermission,
)


class HealthCheckView(viewsets.ViewSet):

    permission_classes = [AllowAny]

    def list(self, request):
        return Response({
            'status': 'success',
            'message': 'Carton RFID API is running'
        })


class ItemMasterViewSet(viewsets.ModelViewSet):

    permission_classes = [WindowsAPIKeyPermission]

    queryset = ItemMaster.objects.all().order_by('item_code')
    serializer_class = ItemMasterSerializer


class PackingListViewSet(viewsets.ModelViewSet):

    permission_classes = [PackingListAPIKeyPermission]

    queryset = PackingList.objects.prefetch_related(
        'items__item_master'
    ).order_by('-created_at')

    serializer_class = PackingListSerializer

    @action(detail=False, methods=['get'], url_path='by-barcode')
    def by_barcode(self, request):

        barcode_url = request.query_params.get('barcode_url')

        if not barcode_url:
            return Response(
                {'error': 'barcode_url parameter is required'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            packing_list = self.get_queryset().get(
                barcode_url=barcode_url
            )
        except PackingList.DoesNotExist:
            raise NotFound(
                'No packing list found for this barcode.'
            )

        serializer = self.get_serializer(packing_list)

        return Response(serializer.data)