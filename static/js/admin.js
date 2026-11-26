// =========================================================
// File: admin.js
// Deskripsi: Logika umum untuk halaman admin
// =========================================================

// Fungsi buka modal
function bukaModal(idModal) {
    document.getElementById(idModal).classList.add('tampil');
}

// Fungsi tutup modal
function tutupModal(idModal) {
    document.getElementById(idModal).classList.remove('tampil');
}

// Fungsi tampilkan notifikasi
function tampilNotifikasi(pesan, tipe) {
    var notif = document.getElementById('notifikasi');
    if (!notif) return;

    notif.textContent = pesan;
    notif.className = 'notifikasi tampil notifikasi-' + (tipe === 'sukses' ? 'sukses' : 'gagal');

    // Otomatis hilang setelah 3 detik
    setTimeout(function() {
        notif.classList.remove('tampil');
    }, 3000);
}
