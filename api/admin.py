from django.contrib import admin
from .models import ItemMaster, PackingList, PackingListItem


@admin.register(ItemMaster)
class ItemMasterAdmin(admin.ModelAdmin):
    list_display = ('item_code', 'item_name', 'created_at')
    search_fields = ('item_code', 'item_name')


class PackingListItemInline(admin.TabularInline):
    model = PackingListItem
    extra = 1
    autocomplete_fields = ('item_master',)


@admin.register(PackingList)
class PackingListAdmin(admin.ModelAdmin):
    list_display = ('packing_list_number', 'name', 'barcode_url', 'created_at')
    search_fields = ('packing_list_number', 'name')
    inlines = [PackingListItemInline]