# src/utils.py

from pathlib import Path
import csv
import os
import pickle
from typing import Tuple, List, Any


def get_data_paths() -> Tuple[Path, Path, Path]:
    """
    Mengembalikan path penting:
    - faces_dir: folder foto wajah
    - encodings_path: file pickle encoding wajah
    - attendance_path: file CSV presensi
    """
    faces_dir = Path("data/faces")
    encodings_path = Path("data/encodings.pickle")
    attendance_path = Path("data/attendance.csv")
    return faces_dir, encodings_path, attendance_path


def ensure_directories() -> None:
    """Buat folder data/faces kalau belum ada."""
    faces_dir, _, _ = get_data_paths()
    faces_dir.mkdir(parents=True, exist_ok=True)


def save_encodings(encodings: List[Any], names: List[str], encodings_path: Path) -> None:
    """Simpan encoding wajah ke file pickle."""
    encodings_path.parent.mkdir(parents=True, exist_ok=True)
    data = {"encodings": encodings, "names": names}
    with encodings_path.open("wb") as f:
        pickle.dump(data, f)
    print(f"[INFO] Encoding wajah disimpan ke: {encodings_path.resolve()}")


def load_encodings(encodings_path: Path) -> Tuple[List[Any], List[str]]:
    """Load encoding wajah dari file pickle."""
    if not encodings_path.exists():
        raise FileNotFoundError(
            f"File encodings tidak ditemukan: {encodings_path}. "
            f"Jalankan dulu: python src/encode_faces.py"
        )

    with encodings_path.open("rb") as f:
        data = pickle.load(f)
    encodings = data.get("encodings", [])
    names = data.get("names", [])
    return encodings, names


def mark_attendance(name: str, attendance_path: Path) -> None:
    """
    Menulis presensi ke CSV.
    Jika file belum ada, buat dengan header.
    Satu orang hanya dicatat sekali per eksekusi program,
    tapi pengecekan "sudah presensi hari ini" bisa ditambah nanti.
    """
    from datetime import datetime

    attendance_path.parent.mkdir(parents=True, exist_ok=True)
    file_exists = attendance_path.exists()

    now = datetime.now()
    tanggal = now.strftime("%Y-%m-%d")
    waktu = now.strftime("%H:%M:%S")

    with attendance_path.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["nama", "tanggal", "waktu"])
        writer.writerow([name, tanggal, waktu])

    print(f"[ATTENDANCE] {name} hadir pada {tanggal} {waktu}")
