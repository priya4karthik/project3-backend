from django.db.models import Q
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Product, Category
from .serializers import ProductSerializer, CategorySerializer


class ProductSearchView(APIView):
    """
    Optimized product search endpoint.

    Query params:
      q         – search term (matches name + description)
      category  – category id filter
      min_price – minimum price filter
      max_price – maximum price filter
      sort      – one of: price_asc | price_desc | rating | newest (default: newest)
      page      – page number (default 1)
      limit     – results per page (default 20, max 100)
    """

    def get(self, request):
        q         = request.query_params.get("q", "").strip()
        category  = request.query_params.get("category", "")
        min_price = request.query_params.get("min_price", "")
        max_price = request.query_params.get("max_price", "")
        sort      = request.query_params.get("sort", "newest")
        page      = max(int(request.query_params.get("page",  1)), 1)
        limit     = min(int(request.query_params.get("limit", 20)), 100)

        # ── Base queryset with related data in one query ──────────────────────
        qs = Product.objects.select_related("category").all()

        # ── Full-text-style search on name + description ──────────────────────
        if q:
            qs = qs.filter(
                Q(name__icontains=q) | Q(description__icontains=q)
            )

        # ── Filters ───────────────────────────────────────────────────────────
        if category:
            qs = qs.filter(category__id=category)
        if min_price:
            qs = qs.filter(price__gte=float(min_price))
        if max_price:
            qs = qs.filter(price__lte=float(max_price))

        # ── Sorting ───────────────────────────────────────────────────────────
        SORT_MAP = {
            "price_asc":  "price",
            "price_desc": "-price",
            "rating":     "-rating",
            "newest":     "-created_at",
        }
        qs = qs.order_by(SORT_MAP.get(sort, "-created_at"))

        # ── Pagination ────────────────────────────────────────────────────────
        total   = qs.count()
        offset  = (page - 1) * limit
        products = qs[offset: offset + limit]

        serializer = ProductSerializer(products, many=True)
        return Response({
            "total":    total,
            "page":     page,
            "limit":    limit,
            "pages":    (total + limit - 1) // limit,
            "results":  serializer.data,
        }, status=status.HTTP_200_OK)


class CategoryListView(APIView):
    """Return all categories for filter dropdowns."""

    def get(self, request):
        categories = Category.objects.all().order_by("name")
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data)
