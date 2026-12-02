from django.db import models


class ItemMaster(models.Model):
    item_code = models.CharField(max_length=100, unique=True)
    item_name = models.CharField(max_length=255)
    description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.item_code} - {self.item_name}"


class PackingList(models.Model):
    packing_list_number = models.CharField(max_length=100, unique=True)
    name = models.CharField(max_length=255)

    barcode_url = models.URLField(
        max_length=1000,
        unique=True,
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.packing_list_number


class PackingListItem(models.Model):
    packing_list = models.ForeignKey(
        PackingList,
        on_delete=models.PROTECT,
        related_name='items'
    )

    item_master = models.ForeignKey(
        ItemMaster,
        on_delete=models.PROTECT,
        related_name='packing_list_items'
    )

    expected_epc = models.CharField(max_length=128)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['packing_list', 'expected_epc'],
                name='unique_epc_per_packing_list'
            )
        ]

    def __str__(self):
        return f"{self.item_master.item_code} - {self.expected_epc}"