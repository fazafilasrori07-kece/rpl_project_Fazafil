from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Mahasiswa

def index(request):
    context = {
        'judul': 'Halo Mahasiswa',
        'deskripsi': 'Contoh halaman index menggunakan Django templates dan static files.'
    }
    return render(request, 'mahasiswa/index.html', context)

@login_required(login_url='/accounts/login/')

def daftar_mahasiswa(request):
    mahasiswas = Mahasiswa.objects.all()
    return render(request, 'mahasiswa/daftar.html', {'mahasiswas': mahasiswas})

def tambah_mahasiswa(request):
    if request.method == 'POST':
        print(request.POST)  # cek di terminal
        nim = request.POST.get('nim', '')
        nama = request.POST.get('nama', '')
        programstudi = request.POST.get('programstudi', '')
        Mahasiswa.objects.create(nim=nim, nama=nama, programstudi=programstudi)
        return redirect('daftar_mahasiswa')
    return render(request, 'mahasiswa/tambah.html')

def edit_mahasiswa(request, id):
    mhs = Mahasiswa.objects.get(id=id)
    if request.method == 'POST':
        mhs.nim = request.POST.get('nim', '')
        mhs.nama = request.POST.get('nama', '')
        mhs.programstudi = request.POST.get('programstudi', '')
        mhs.save()
        return redirect('daftar_mahasiswa')
    return render(request, 'mahasiswa/edit.html', {'mhs': mhs})

def hapus_mahasiswa(request, id):
    mhs = Mahasiswa.objects.get(id=id)
    mhs.delete()
    return redirect('daftar_mahasiswa')