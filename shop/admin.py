from django.contrib import admin
from django.urls import reverse
from django.utils.html import format_html

from .models import ContactMessage, Product, FeaturedProduct


class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "created_at", "reply")

    def reply(self, obj):
        return format_html(
            '<a href="mailto:{}?subject=Response from Smoke City">Reply</a>',
            obj.email
        )

    reply.short_description = "Respond"


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "price",
        "category",
        "in_stock",
        "delete_link",
    )

    def delete_link(self, obj):
        url = reverse("admin:shop_product_delete", args=[obj.pk])
        return format_html(
            '<a style="color:red;font-weight:bold;" href="{}">🗑 Delete</a>',
            url
        )

    delete_link.short_description = "Delete"


@admin.register(FeaturedProduct)
class FeaturedProductAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "price",
        "active",
        "delete_link",
    )

    def delete_link(self, obj):
        url = reverse("admin:shop_featuredproduct_delete", args=[obj.pk])
        return format_html(
            '<a style="color:red;font-weight:bold;" href="{}">🗑 Delete</a>',
            url
        )

    delete_link.short_description = "Delete"


admin.site.register(ContactMessage, ContactMessageAdmin)