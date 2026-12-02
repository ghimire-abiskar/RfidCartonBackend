from django.db import transaction
from rest_framework import serializers

from .models import ItemMaster, PackingList, PackingListItem


class ItemMasterSerializer(serializers.ModelSerializer):

    class Meta:
        model = ItemMaster
        fields = [
            'id',
            'item_code',
            'item_name',
            'description',
            'created_at',
            'updated_at',
        ]

        read_only_fields = ['id', 'created_at', 'updated_at']


class PackingListItemSerializer(serializers.ModelSerializer):

    item_master_id = serializers.PrimaryKeyRelatedField(
        source='item_master',
        queryset=ItemMaster.objects.all(),
        write_only=True
    )

    item_code = serializers.CharField(
        source='item_master.item_code',
        read_only=True
    )

    item_name = serializers.CharField(
        source='item_master.item_name',
        read_only=True
    )

    class Meta:
        model = PackingListItem
        fields = [
            'id',
            'item_master_id',
            'item_code',
            'item_name',
            'expected_epc',
        ]

        read_only_fields = ['id']


class PackingListSerializer(serializers.ModelSerializer):

    items = PackingListItemSerializer(many=True)

    class Meta:
        model = PackingList
        fields = [
            'id',
            'packing_list_number',
            'name',
            'barcode_url',
            'items',
            'created_at',
            'updated_at',
        ]

        read_only_fields = ['id', 'created_at', 'updated_at']

    @transaction.atomic
    def create(self, validated_data):
        items_data = validated_data.pop('items')

        packing_list = PackingList.objects.create(**validated_data)

        for item_data in items_data:
            PackingListItem.objects.create(
                packing_list=packing_list,
                **item_data
            )

        return packing_list

    @transaction.atomic
    def update(self, instance, validated_data):
        items_data = validated_data.pop('items', None)

        instance = super().update(instance, validated_data)

        if items_data is not None:
            instance.items.all().delete()

            for item_data in items_data:
                PackingListItem.objects.create(
                    packing_list=instance,
                    **item_data
                )

        return instance