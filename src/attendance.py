# src/attendance.py

import cv2
import face_recognition
import numpy as np
from typing import Set

from utils import (
    get_data_paths,
    ensure_directories,
    load_encodings,
    mark_attendance,
)


def main() -> None:
    ensure_directories()
    _, encodings_path, attendance_path = get_data_paths()

    # load encoding wajah
    known_encodings, known_names = load_encodings(encodings_path)
    print(f"[INFO] Memuat {len(known_names)} wajah terdaftar.")

    # buka webcam (0 = camera default)
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("[ERROR] Tidak bisa membuka webcam.")
        return

    print("[INFO] Tekan 'q' untuk keluar dari program.")

    # set untuk menyimpan siapa saja yang sudah absen di sesi ini
    already_marked: Set[str] = set()

    while True:
        ret, frame = cap.read()
        if not ret:
            print("[ERROR] Gagal membaca frame dari kamera.")
            break

        # perkecil gambar untuk mempercepat proses
        small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
        rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

        # deteksi wajah di frame kecil
        face_locations = face_recognition.face_locations(rgb_small_frame)
        face_encodings = face_recognition.face_encodings(
            rgb_small_frame, face_locations
        )

        names_in_frame = []

        for face_encoding in face_encodings:
            # bandingkan ke seluruh known_encodings
            matches = face_recognition.compare_faces(known_encodings, face_encoding, tolerance=0.5)
            face_distances = face_recognition.face_distance(
                known_encodings, face_encoding
            )

            name = "Unknown"

            if len(face_distances) > 0:
                best_match_index = np.argmin(face_distances)
                if matches[best_match_index]:
                    name = known_names[best_match_index]

            names_in_frame.append(name)

        # gambar kotak & nama di frame asli (skala dikembalikan)
        for (top, right, bottom, left), name in zip(face_locations, names_in_frame):
            top *= 4
            right *= 4
            bottom *= 4
            left *= 4

            color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)

            cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
            cv2.rectangle(frame, (left, bottom - 30), (right, bottom), color, cv2.FILLED)
            cv2.putText(
                frame,
                name,
                (left + 6, bottom - 8),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 255, 255),
                1,
            )

            # jika wajah dikenal dan belum ditandai presensi di sesi ini
            if name != "Unknown" and name not in already_marked:
                mark_attendance(name, attendance_path)
                already_marked.add(name)

        # tampilkan frame
        cv2.imshow("Face Attendance", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord("q") or key == 27:  # 'q' atau ESC
            print("[INFO] Program dihentikan oleh user.")
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
