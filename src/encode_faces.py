# src/encode_faces.py

from pathlib import Path
import face_recognition
import numpy as np
from utils import get_data_paths, ensure_directories, save_encodings


def main() -> None:
    ensure_directories()
    faces_dir, encodings_path, _ = get_data_paths()

    image_paths = []
    for ext in ("*.jpg", "*.jpeg", "*.png"):
        image_paths.extend(faces_dir.glob(ext))

    if not image_paths:
        print(f"[WARN] Tidak ada gambar di folder: {faces_dir}")
        print("Silakan tambahkan foto wajah ke folder tersebut, misal: data/faces/andi.jpg")
        return

    known_encodings = []
    known_names = []

    print(f"[INFO] Ditemukan {len(image_paths)} file gambar. Memulai proses encoding...")

    for img_path in image_paths:
        name = img_path.stem  # nama file tanpa ekstensi
        print(f"[INFO] Memproses {img_path.name} sebagai '{name}'")

        # load gambar
        image = face_recognition.load_image_file(str(img_path))

        # mencari lokasi wajah
        boxes = face_recognition.face_locations(image, model="hog")
        if len(boxes) == 0:
            print(f"[WARN] Tidak ditemukan wajah pada {img_path.name}, dilewati.")
            continue

        # ambil encoding (asumsi satu wajah per gambar)
        encodings = face_recognition.face_encodings(image, boxes)

        if not encodings:
            print(f"[WARN] Gagal membuat encoding untuk {img_path.name}, dilewati.")
            continue

        known_encodings.append(encodings[0])
        known_names.append(name)

    if not known_encodings:
        print("[ERROR] Tidak ada encoding yang berhasil dibuat. Periksa kembali gambar-gambarnya.")
        return

    save_encodings(known_encodings, known_names, encodings_path)
    print("[DONE] Proses encoding selesai.")


if __name__ == "__main__":
    main()
