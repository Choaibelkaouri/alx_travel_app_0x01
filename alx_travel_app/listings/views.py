from rest_framework import permissions, viewsets

from .models import Listing, Booking
from .serializers import ListingSerializer, BookingSerializer


class ListingViewSet(viewsets.ModelViewSet):
    """API endpoint that allows listings to be viewed or edited.

    Provides full CRUD operations for the Listing model.
    """

    queryset = Listing.objects.all()
    serializer_class = ListingSerializer
    permission_classes = [permissions.AllowAny]


class BookingViewSet(viewsets.ModelViewSet):
    """API endpoint that allows bookings to be viewed or edited.

    Provides full CRUD operations for the Booking model.
    """

    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [permissions.AllowAny]
