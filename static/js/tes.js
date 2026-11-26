// =========================================================
// File: tes.js
// Deskripsi: Logika untuk halaman kuesioner tes kecemasan.
//            Menampilkan 7 pertanyaan klinis GAD-7.
// =========================================================

var daftarPertanyaan = [];
var pertanyaanSaatIni = 0;

document.addEventListener('DOMContentLoaded', function() {
    // Validasi Kelengkapan Profil Pengguna
    var usia = document.getElementById('usiaUser').value;
    var jenis_kelamin = document.getElementById('jenisKelaminUser').value;
    var status = document.getElementById('statusUser').value;

    if (!usia || !jenis_kelamin || !status || usia === '0' || usia === '') {
        alert('Mohon lengkapi profil Anda (usia, jenis kelamin, dan status pekerjaan/pendidikan) terlebih dahulu sebelum melakukan tes.');
        window.location.href = '/'; // Redirect ke beranda karena tidak ada halaman ubah profil terpisah
        return;
    }

    muatPertanyaan();
});

function muatPertanyaan() {
    document.getElementById('loadingTes').classList.add('tampil');

    fetch('/api/gejala/aktif')
        .then(function(r) { return r.json(); })
        .then(function(res) {
            document.getElementById('loadingTes').classList.remove('tampil');

            if (res.status && res.data.length > 0) {
                // Pertanyaan 1 - 7: GAD-7 (dari DB)
                daftarPertanyaan = res.data;
                renderPertanyaan();
                document.getElementById('tesNavigasi').style.display = 'flex';
                tampilPertanyaan(0);
            } else {
                document.getElementById('daftarPertanyaan').innerHTML = 
                    '<div class="card text-center"><p>Tidak ada pertanyaan aktif saat ini.</p></div>';
            }
        })
        .catch(function() {
            document.getElementById('loadingTes').classList.remove('tampil');
            document.getElementById('daftarPertanyaan').innerHTML = 
                '<div class="card text-center"><p>Gagal memuat pertanyaan.</p></div>';
        });
}

function renderPertanyaan() {
    var container = document.getElementById('daftarPertanyaan');
    container.innerHTML = '';

    // Opsi GAD-7 (Pertanyaan 1-7)
    var opsiLabelGad7 = [
        'Tidak pernah',
        'Beberapa hari',
        'Lebih dari separuh hari',
        'Hampir setiap hari'
    ];

    daftarPertanyaan.forEach(function(p, index) {
        var div = document.createElement('div');
        div.className = 'tes-pertanyaan';
        div.id = 'pertanyaan-' + index;

        var html = '<div class="tes-nomor">Pertanyaan ' + (index + 1) + ' dari ' + daftarPertanyaan.length + '</div>';
        
        // PERTANYAAN 1-7: GAD-7 CLINICAL
        html += '<div class="tes-instrumen-label label-gad7">[Instrumen GAD-7]</div>';
        html += '<div class="tes-pertanyaan-utama">' + p.pertanyaan + '</div>';
        html += '<div class="tes-keterangan">Selama 2 minggu terakhir, seberapa sering Anda merasa terganggu oleh hal di atas?</div>';
        html += '<div class="tes-opsi">';
        for (var i = 0; i <= 3; i++) {
            html += '<label>';
            html += '<input type="radio" name="jawaban_' + index + '" value="' + i + '"> ';
            html += '<span>' + opsiLabelGad7[i] + '</span>';
            html += '</label>';
        }

        html += '</div>';
        div.innerHTML = html;
        container.appendChild(div);
    });
}

function tampilPertanyaan(index) {
    pertanyaanSaatIni = index;

    // Sembunyikan semua pertanyaan
    var semuaPertanyaan = document.querySelectorAll('.tes-pertanyaan');
    semuaPertanyaan.forEach(function(el) {
        el.classList.remove('aktif');
    });

    // Tampilkan pertanyaan aktif
    var pertanyaanAktif = document.getElementById('pertanyaan-' + index);
    if (pertanyaanAktif) {
        pertanyaanAktif.classList.add('aktif');
    }

    // Update progress
    var progress = ((index + 1) / daftarPertanyaan.length) * 100;
    document.getElementById('progressBar').style.width = progress + '%';
    document.getElementById('progressText').textContent = 'Pertanyaan ' + (index + 1) + ' dari ' + daftarPertanyaan.length;

    // Tombol navigasi
    document.getElementById('btnSebelumnya').style.display = index === 0 ? 'none' : 'inline-block';

    if (index === daftarPertanyaan.length - 1) {
        document.getElementById('btnSelanjutnya').style.display = 'none';
        document.getElementById('btnKirim').style.display = 'inline-block';
    } else {
        document.getElementById('btnSelanjutnya').style.display = 'inline-block';
        document.getElementById('btnKirim').style.display = 'none';
    }

    // Sembunyikan pesan validasi
    document.getElementById('pesanValidasi').style.display = 'none';
}

function pertanyaanSelanjutnya() {
    // Validasi jawaban sudah dipilih
    var nameAttr = 'jawaban_' + pertanyaanSaatIni;
    var terpilih = document.querySelector('input[name="' + nameAttr + '"]:checked');

    if (!terpilih) {
        document.getElementById('pesanValidasi').style.display = 'block';
        return;
    }

    if (pertanyaanSaatIni < daftarPertanyaan.length - 1) {
        tampilPertanyaan(pertanyaanSaatIni + 1);
    }
}

function pertanyaanSebelumnya() {
    if (pertanyaanSaatIni > 0) {
        tampilPertanyaan(pertanyaanSaatIni - 1);
    }
}

function kirimTes(event) {
    event.preventDefault();

    // Ambil data demografi dari hidden inputs
    var usia = document.getElementById('usiaUser').value;
    var jenis_kelamin = document.getElementById('jenisKelaminUser').value;
    var status = document.getElementById('statusUser').value;
    
    var payload = {
        usia: parseInt(usia) || 0,
        jenis_kelamin: jenis_kelamin,
        status: status
    };

    // Mapping kode gejala ke nama field model SVM
    var mapKodeKeFitur = {
        'G01': 'gad1_gugup',
        'G02': 'gad2_kontrol_khawatir',
        'G03': 'gad3_banyak_khawatir',
        'G04': 'gad4_sulit_rileks',
        'G05': 'gad5_gelisah',
        'G06': 'gad6_mudah_kesal',
        'G07': 'gad7_takut_buruk'
    };

    var detailJawaban = [];

    for (var i = 0; i < daftarPertanyaan.length; i++) {
        var nameAttr = 'jawaban_' + i;
        var terpilih = document.querySelector('input[name="' + nameAttr + '"]:checked');

        if (!terpilih) {
            tampilPertanyaan(i);
            document.getElementById('pesanValidasi').style.display = 'block';
            return;
        }

        var p = daftarPertanyaan[i];
        
        // INSTRUMEN GAD-7
        var featureName = mapKodeKeFitur[p.kode_gejala];
        var scoreVal = parseInt(terpilih.value);
        payload[featureName] = scoreVal;
        
        detailJawaban.push({
            id_gejala: p.id_gejala,
            nilai_jawaban: scoreVal
        });
    }

    payload.jawaban = detailJawaban;

    // Konfirmasi
    if (!confirm('Apakah Anda yakin ingin mengirim jawaban?')) {
        return;
    }

    var btnKirim = document.getElementById('btnKirim');
    var originalText = btnKirim.innerHTML;
    btnKirim.innerHTML = '<i class="fa fa-spinner fa-spin"></i> Mengirim...';
    btnKirim.disabled = true;

    fetch('/api/prediksi', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
    })
    .then(function(r) { return r.json(); })
    .then(function(res) {
        if (res.status === true || res.status === 'success') {
            var idHasil = res.id_hasil || (res.data ? res.data.id_hasil : null);
            window.location.href = '/hasil-tes/' + idHasil;
        } else {
            alert(res.message || res.pesan || 'Gagal menyimpan hasil tes.');
            btnKirim.innerHTML = originalText;
            btnKirim.disabled = false;
        }
    })
    .catch(function() {
        alert('Terjadi kesalahan koneksi. Silakan coba lagi.');
        btnKirim.innerHTML = originalText;
        btnKirim.disabled = false;
    });
}
