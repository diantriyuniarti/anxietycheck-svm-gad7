// =========================================================
// File: daftar.js
// Deskripsi: Logika untuk halaman pendaftaran
// =========================================================

function prosesDaftar(event) {
    event.preventDefault();

    var nama = document.getElementById('nama').value.trim();
    var username = document.getElementById('username').value.trim();
    var email = document.getElementById('email').value.trim();
    var password = document.getElementById('password').value.trim();
    var konfirmasi = document.getElementById('konfirmasi').value.trim();
    var jenisKelamin = document.getElementById('jenis_kelamin').value;
    var usia = document.getElementById('usia').value;
    var pendidikan = document.getElementById('pendidikan').value;
    var setujuPrivasi = document.getElementById('setuju_privasi');
    var btnDaftar = document.getElementById('btnDaftar');
    var pesanDiv = document.getElementById('pesanDaftar');

    // Validasi
    if (!nama || !username || !email || !password || !konfirmasi || !jenisKelamin || !usia || !pendidikan) {
        tampilPesan(pesanDiv, 'Semua kolom wajib diisi.', 'gagal');
        return;
    }

    if (setujuPrivasi && !setujuPrivasi.checked) {
        tampilPesan(pesanDiv, 'Anda wajib menyetujui Kebijakan Privasi untuk mendaftar.', 'gagal');
        return;
    }

    if (password.length < 8) {
        tampilPesan(pesanDiv, 'Password minimal 8 karakter.', 'gagal');
        return;
    }

    if (password !== konfirmasi) {
        tampilPesan(pesanDiv, 'Password dan konfirmasi password tidak sama.', 'gagal');
        return;
    }

    var usiaInt = parseInt(usia);
    if (usiaInt < 14 || usiaInt > 29) {
        tampilPesan(pesanDiv, 'Usia harus dalam rentang Generasi Z (14-29 tahun).', 'gagal');
        return;
    }

    // Proses daftar
    btnDaftar.textContent = 'Memproses...';
    btnDaftar.disabled = true;

    fetch('/api/daftar', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            nama: nama,
            username: username,
            email: email,
            password: password,
            konfirmasi_password: konfirmasi,
            jenis_kelamin: jenisKelamin,
            usia: usiaInt,
            pendidikan_pekerjaan: pendidikan
        })
    })
    .then(function(response) { return response.json(); })
    .then(function(data) {
        btnDaftar.textContent = 'Daftar';
        btnDaftar.disabled = false;

        if (data.status) {
            tampilPesan(pesanDiv, data.pesan, 'sukses');
            setTimeout(function() {
                window.location.href = '/login?pesan=daftar';
            }, 1000);
        } else {
            tampilPesan(pesanDiv, data.pesan, 'gagal');
        }
    })
    .catch(function(error) {
        btnDaftar.textContent = 'Daftar';
        btnDaftar.disabled = false;
        tampilPesan(pesanDiv, 'Terjadi kesalahan. Silakan coba lagi.', 'gagal');
    });
}

function tampilPesan(element, pesan, tipe) {
    element.textContent = pesan;
    element.className = 'login-pesan tampil ' + tipe;
}
