from django.contrib import admin
from myapp.models import *
from django.http import HttpResponse
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet

def export_to_pdf(modeladmin, request, queryset):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="report.pdf"'

    doc = SimpleDocTemplate(response, pagesize=letter)

    elements = []

    # 👉 Add Styles
    styles = getSampleStyleSheet()

    # 👉 Add Title
    title = Paragraph("Payment Report", styles['Title'])
    elements.append(title)

    # 👉 Add Space after title
    elements.append(Spacer(1, 20))

    # Table Style
    style = TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.grey),
        ('TEXTCOLOR', (0,0), (-1,0), colors.green),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,0), 14),
        ('BOTTOMPADDING', (0,0), (-1,0), 12),
        ('BACKGROUND', (0,1), (-1,-1), colors.aquamarine),
        ('GRID', (0,0), (-1,-1), 1, colors.red),
    ])

    # Headers
    headers = ['User', 'Total', 'Payment Method', 'Payment Status', 'Order ID']

    # Data
    data = []
    for obj in queryset:
        data.append([
            str(obj.user),
            str(obj.total),
            str(obj.paymentMethod),
            str(obj.paymentStatus),
            str(obj.razorpay_order_id)
        ])

    # Table
    table = Table([headers] + data)
    table.setStyle(style)

    elements.append(table)

    doc.build(elements)

    return response

export_to_pdf.short_description = "Export to PDF"





@admin.register(Registration)
class DisplayUsers(admin.ModelAdmin):
    list_display = ["id", "username", "email", "phone", "password", "role", "status", "timestamp"]


@admin.register(Categories)
class DisplayCategories(admin.ModelAdmin):
    list_display = ["name", "CategoryImage", "CategoryIcons", "timestamp"]


@admin.register(Brands)
class DisplayBrands(admin.ModelAdmin):
    list_display = ["name", "BrandLogo", "timestamp"]


@admin.register(Sizes)
class DisplaySizes(admin.ModelAdmin):
    list_display = ["sizeChar", "sizeWord", "timestamp"]


@admin.register(Tags)
class DisplayTags(admin.ModelAdmin):
    list_display = ["name", "timestamp"]


@admin.register(Color)
class DisplayColors(admin.ModelAdmin):
    list_display = ["name", "colorcode","timestamp"]


@admin.register(Products)
class DisplayProducts(admin.ModelAdmin):
    list_display = ["name", "category", "brand", "price", "description", "ProductPhoto", "stock", "avgRatings","reviews", "isFeatured", "isTrending", "timestamp"]


@admin.register(ProductImages)
class DisplayProductImages(admin.ModelAdmin):
    list_display = ["product", "ProductImages", "timestamp"]


@admin.register(Contact)
class DisplayContacts(admin.ModelAdmin):
    list_display = ["name", "email", "phone", "subject", "message", "status", "timestamp"]


@admin.register(Wishlist)
class DisplayWishlist(admin.ModelAdmin):
    list_display = ["product", "user", "timestamp"]

@admin.register(ProductCart)
class DisplayCart(admin.ModelAdmin):
    list_display = ["product", "user", "price", "qty", "total", "cartStatus", "orderId", "timeStamp"]


@admin.register(Order)
class DisplayOrders(admin.ModelAdmin):
    list_display = ["user", "total", "paymentMethod", "paymentStatus", "remarks", "address", "orderStatus", "timestamp"]
    actions = [export_to_pdf]
