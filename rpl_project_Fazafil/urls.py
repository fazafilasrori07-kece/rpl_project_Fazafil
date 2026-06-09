from django.views.generic import RedirectView
from django.contrib import admin
from django.urls import path, include  # tambahkan include
urlpatterns = [
path('', RedirectView.as_view(url='/mahasiswa/')),
path('admin/', admin.site.urls),
path('mahasiswa/', include('mahasiswa.urls')),  # Tambahkan baris ini
path('accounts/', include('accounts.urls')),
]
