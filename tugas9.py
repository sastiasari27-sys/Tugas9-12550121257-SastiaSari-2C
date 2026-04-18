# Mixin untuk autentikasi saat login
class LoginRequiredMixin:
    def process(self):
        print("Mengecek status login...")
        print("User berhasil login.")
        # super() mengikuti urutan MRO, bukan sekadar parent langsung 
        super().process()

# Mixin untuk pengecekan permission
class PermissionRequiredMixin:
    def process(self):
        print("Mengecek permission...")
        print("User memiliki akses.")
        super().process()

# Class dasar untuk View
class Base:
    def process(self):
        print("Selesai")

# Implementasi MyView dengan urutan MRO yang benar [cite: 185]
# Urutan: LoginRequiredMixin (kiri) memiliki prioritas lebih tinggi [cite: 189, 191]
class MyView(LoginRequiredMixin, PermissionRequiredMixin, Base):
    pass

# Membuat objek
app = MyView()

# Menjalankan proses
app.process()

# Menampilkan urutan MRO untuk verifikasi [cite: 186, 189]
print("\nUrutan MRO:")
print(MyView.__mro__)