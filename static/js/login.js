// =========================================================
// File: login.js
// Deskripsi: Logika untuk halaman login
// =========================================================

function prosesLogin(event) {
    event.preventDefault();

    var email = document.getElementById('email').value.trim();
    var password = document.getElementById('password').value.trim();
    var btnLogin = document.getElementById('btnLogin');
    var pesanDiv = document.getElementById('pesanLogin');

    // Validasi
    if (!email || !password) {
        tampilPesan(pesanDiv, 'Email dan password wajib diisi.', 'gagal');
        return;
    }

    // Proses login
    btnLogin.textContent = 'Memproses...';
    btnLogin.disabled = true;

    fetch('/api/login', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email: email, password: password })
    })
    .then(function(response) { return response.json(); })
    .then(function(data) {
        btnLogin.textContent = 'Masuk';
        btnLogin.disabled = false;

        if (data.status) {
            tampilPesan(pesanDiv, 'Login berhasil! Mengalihkan...', 'sukses');
            setTimeout(function() {
                window.location.href = data.data.redirect;
            }, 500);
        } else {
            tampilPesan(pesanDiv, data.pesan, 'gagal');
        }
    })
    .catch(function(error) {
        btnLogin.textContent = 'Masuk';
        btnLogin.disabled = false;
        tampilPesan(pesanDiv, 'Terjadi kesalahan. Silakan coba lagi.', 'gagal');
    });
}

function tampilPesan(element, pesan, tipe) {
    element.textContent = pesan;
    element.className = 'login-pesan tampil ' + tipe;
}

// Cek apakah ada pesan sukses dari redirect
document.addEventListener('DOMContentLoaded', function() {
    var params = new URLSearchParams(window.location.search);
    if (params.get('pesan') === 'logout') {
        var pesanDiv = document.getElementById('pesanLogin');
        tampilPesan(pesanDiv, 'Anda telah berhasil keluar.', 'sukses');
    }
    if (params.get('pesan') === 'daftar') {
        var pesanDiv = document.getElementById('pesanLogin');
        tampilPesan(pesanDiv, 'Pendaftaran berhasil! Silakan login.', 'sukses');
    }
    if (params.get('pesan') === 'reset') {
        var pesanDiv = document.getElementById('pesanLogin');
        tampilPesan(pesanDiv, 'Password berhasil direset! Silakan masuk.', 'sukses');
    }
});
