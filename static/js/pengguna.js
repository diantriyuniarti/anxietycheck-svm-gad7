// =========================================================
// File: pengguna.js
// Deskripsi: Logika untuk halaman riwayat tes pengguna
// =========================================================

document.addEventListener('DOMContentLoaded', function() {
    muatRiwayat();
});

function muatRiwayat() {
    document.getElementById('loadingRiwayat').classList.add('tampil');

    fetch('/api/hasil-tes')
        .then(function(r) { return r.json(); })
        .then(function(res) {
            document.getElementById('loadingRiwayat').classList.remove('tampil');
            document.getElementById('kontenRiwayat').style.display = 'block';

            var tbody = document.getElementById('tabelRiwayat');
            tbody.innerHTML = '';

            if (res.status && res.data.length > 0) {
                res.data.forEach(function(h, i) {
                    var kategoriLower = h.kategori_kecemasan.toLowerCase();
                    tbody.innerHTML += '<tr>' +
                        '<td>' + (i + 1) + '</td>' +
                        '<td>' + h.dibuat_pada + '</td>' +
                        '<td>' + h.skor_gad7 + '</td>' +
                        '<td>' + h.hasil_svm + '</td>' +
                        '<td><span class="badge badge-' + kategoriLower + '">' + h.kategori_kecemasan + '</span></td>' +
                        '<td>' +
                        '  <a href="/hasil-tes/' + h.id_hasil + '" class="btn btn-utama btn-kecil"><i class="fa fa-eye"></i> Detail</a>' +
                        '  <a href="/api/hasil-tes/' + h.id_hasil + '/download-pdf" class="btn btn-sukses btn-kecil" style="margin-left: 5px;"><i class="fa fa-file-pdf"></i> PDF</a>' +
                        '</td>' +
                        '</tr>';
                });
            } else {
                document.getElementById('pesanKosong').style.display = 'block';
            }
        })
        .catch(function() {
            document.getElementById('loadingRiwayat').classList.remove('tampil');
            document.getElementById('kontenRiwayat').style.display = 'block';
            document.getElementById('pesanKosong').style.display = 'block';
            document.getElementById('pesanKosong').textContent = 'Gagal memuat riwayat tes.';
        });
}
