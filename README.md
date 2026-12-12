# Robot-502-Nur-Hafidzatun-Nabila

Repositori praktikum **Version Control dan CI/CD untuk Robotika**, berisi program pengendali PID sederhana yang dikelola dengan alur kerja Git yang rapi: commit terstruktur, branch, Pull Request, review, CI otomatis, dan rilis bertag.

## Identitas

| | |
|---|---|
| Nama | Nur Hafidzatun Nabila |
| NIM | 4222401012 |
| Mata Kuliah | RET502 - Arsitektur Sistem Robot Cerdas |
| Program Studi | Teknik Robotika |

## Tentang Proyek

Proyek ini adalah latihan membangun fondasi pengembangan robot yang bisa dilacak dan diaudit. Isinya program **PID (Proportional-Integral-Derivative)** berbahasa Python lengkap dengan fitur **anti-windup** pada bagian integral, agar nilai integral tidak membengkak ketika error tidak kunjung hilang.

## Fitur

- Pengendali PID (P, I, dan D) di `firmware/pid.py`
- Anti-windup dengan parameter `integral_limit` (default 50.0)
- Unit test dengan `pytest`
- CI otomatis menggunakan GitHub Actions
- Struktur monorepo untuk seluruh lapisan sistem robot

## Struktur Repositori

```
.
├── hardware/            # skematik, BOM, tautan CAD
├── firmware/            # low level control (program PID dan unit test)
│   ├── pid.py
│   └── test_pid.py
├── ros2_ws/src/         # mid dan high level control
│   ├── robot_description/
│   ├── robot_control/
│   ├── robot_navigation/
│   └── robot_perception/
├── docker/              # lingkungan build
├── docs/                # dokumentasi
└── .github/workflows/   # pipeline CI (ci.yml)
```

Catatan: folder di dalam `hardware/`, `docker/`, `docs/`, dan `ros2_ws/` masih kosong (hanya `.gitkeep`) karena belum dipakai pada praktikum ini.

## Cara Menjalankan

**Prasyarat:** Git dan Python 3.12 atau lebih baru.

```
git clone https://github.com/hafizatunabila/Robot-502-Nur-Hafidzatun-Nabila.git
cd Robot-502-Nur-Hafidzatun-Nabila
python firmware/pid.py
```

Program akan menjalankan simulasi sederhana: posisi dikejar ke target 100 selama 10 langkah, dan hasilnya dicetak per langkah.

## Cara Menjalankan Unit Test

```
pip install pytest
python -m pytest firmware
```

Hasil yang diharapkan: `2 passed`.

## Contoh Penggunaan

```python
from pid import PID

pid = PID(kp=1.2, ki=0.4, kd=0.05, integral_limit=50.0)
output = pid.update(setpoint=100.0, measured=80.0, dt=0.1)
```

## Alur Kerja Git

1. Setiap fitur dikerjakan di branch terpisah, misalnya `feature/anti-windup`.
2. Pesan commit mengikuti **Conventional Commits** (`feat`, `fix`, `docs`, `ci`, dst.).
3. Perubahan masuk ke `main` melalui **Pull Request** setelah direview dan lulus CI.
4. Rilis ditandai dengan tag **Semantic Versioning** (`vMAJOR.MINOR.PATCH`).

## Riwayat Rilis

| Versi | Isi |
|---|---|
| [v0.1.0](https://github.com/hafizatunabila/Robot-502-Nur-Hafidzatun-Nabila/releases/tag/v0.1.0) | Rilis pertama: PID dengan anti-windup, unit test, dan CI |

## Referensi

- Modul Version Control dan CI/CD untuk Robotika, disusun oleh Ryan Satria Wijaya
- [Pro Git](https://git-scm.com/book)
- [Conventional Commits](https://www.conventionalcommits.org)
- [Semantic Versioning](https://semver.org)