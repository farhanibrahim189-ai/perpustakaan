{% extends "base.html" %}
{% block title %}Tambah Buku - Sistem Perpustakaan{% endblock %}

{% block content %}
<div class="mb-6">
    <h1 class="text-2xl font-bold text-slate-800">Tambah Buku Baru</h1>
    <p class="text-slate-500">Lengkapi form di bawah untuk menambahkan data buku</p>
</div>

<div class="bg-white rounded-2xl shadow p-6 max-w-2xl">
    <form method="POST" action="{{ url_for('main.buku_tambah') }}" class="space-y-4">
        <div>
            <label class="block text-sm font-medium text-slate-700 mb-1">Judul Buku</label>
            <input type="text" name="judul" value="{{ form_data.get('judul', '') }}" required
                   class="w-full px-4 py-2 border border-slate-300 rounded-lg focus:ring-2 focus:ring-slate-800 focus:outline-none"
                   placeholder="Contoh: Laskar Pelangi">
        </div>

        <div class="grid grid-cols-2 gap-4">
            <div>
                <label class="block text-sm font-medium text-slate-700 mb-1">Penulis</label>
                <input type="text" name="penulis" value="{{ form_data.get('penulis', '') }}" required
                       class="w-full px-4 py-2 border border-slate-300 rounded-lg focus:ring-2 focus:ring-slate-800 focus:outline-none"
                       placeholder="Nama penulis">
            </div>
            <div>
                <label class="block text-sm font-medium text-slate-700 mb-1">Penerbit</label>
                <input type="text" name="penerbit" value="{{ form_data.get('penerbit', '') }}" required
                       class="w-full px-4 py-2 border border-slate-300 rounded-lg focus:ring-2 focus:ring-slate-800 focus:outline-none"
                       placeholder="Nama penerbit">
            </div>
        </div>

        <div class="grid grid-cols-2 gap-4">
            <div>
                <label class="block text-sm font-medium text-slate-700 mb-1">Tahun Terbit</label>
                <input type="number" name="tahun_terbit" value="{{ form_data.get('tahun_terbit', '') }}" required
                       class="w-full px-4 py-2 border border-slate-300 rounded-lg focus:ring-2 focus:ring-slate-800 focus:outline-none"
                       placeholder="Contoh: 2005">
            </div>
            <div>
                <label class="block text-sm font-medium text-slate-700 mb-1">Stok</label>
                <input type="number" name="stok" value="{{ form_data.get('stok', '') }}" required
                       class="w-full px-4 py-2 border border-slate-300 rounded-lg focus:ring-2 focus:ring-slate-800 focus:outline-none"
                       placeholder="Jumlah stok">
            </div>
        </div>

        <div>
            <label class="block text-sm font-medium text-slate-700 mb-1">ISBN</label>
            <input type="text" name="isbn" value="{{ form_data.get('isbn', '') }}" required
                   class="w-full px-4 py-2 border border-slate-300 rounded-lg focus:ring-2 focus:ring-slate-800 focus:outline-none"
                   placeholder="Nomor ISBN (harus unik)">
        </div>

        <div class="flex gap-3 pt-2">
            <button type="submit"
                    class="bg-slate-800 hover:bg-slate-900 transition text-white px-5 py-2.5 rounded-lg font-semibold text-sm">
                Simpan Buku
            </button>
            <a href="{{ url_for('main.buku_index') }}"
               class="bg-slate-100 hover:bg-slate-200 transition text-slate-700 px-5 py-2.5 rounded-lg font-semibold text-sm">
                Batal
            </a>
        </div>
    </form>
</div>
{% endblock %}
