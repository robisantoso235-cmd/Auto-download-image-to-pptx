# main.py
import os
import requests
import penghilang
import autoppt

def strip_params(url):
    return url.split("?")[0]

def main():

    print("\n=== 1) Membersihkan links.txt ===")

    input_file = r"C:\Users\robis\PycharmProjects\download_coach.py\links.txt"
    output_file = r"C:\Users\robis\PycharmProjects\download_coach.py\linksBersih.txt"

    # Panggil penghilang.py
    cleaned_urls = penghilang.clean_links(input_file, output_file, verbose=False)
    print(f"✔ Links bersih tersimpan di: {output_file}")

    if not cleaned_urls:
        print("⚠ Tidak ada link valid. Proses dihentikan.")
        return

    print("\n=== 2) Mendownload semua gambar ===")

    temp_download_list = []

    for i, raw in enumerate(cleaned_urls, start=1):
        url = strip_params(raw)

        # Anggap semua link scene7/is/image sebagai JPEG asli
        if "scene7.com/is/image" in url:
            filename = f"image_{i}.jpg"
            temp_download_list.append((url, filename))
            continue

        # Jika ada ekstensi jelas, pakai seperti biasa
        if url.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
            ext = url.split(".")[-1]
            filename = f"image_{i}.{ext}"
            temp_download_list.append((url, filename))
            continue

        # Jika tidak tahu, tetap download sebagai .jpg
        filename = f"image_{i}.jpg"
        temp_download_list.append((url, filename))

    if not temp_download_list:
        print("⚠ Tidak ada link gambar valid.")
        return

    # === 3) Tanya nama folder setelah link siap ===
    print("\n=== 3) Masukkan nama folder untuk menyimpan gambar ===")

    base_folder = r"C:\Users\robis\Downloads\JASTIPDIES"

    while True:
        folder_name = input("Masukkan nama folder baru: ").strip()
        folder_path = os.path.join(base_folder, folder_name)

        if os.path.exists(folder_path):
            print("⚠ Folder sudah ada. Masukkan nama lain.")
        else:
            os.makedirs(folder_path)
            print(f"📁 Folder dibuat: {folder_path}")
            break

    print("\n=== 4) Mengunduh gambar ===")
    saved_files = []

    for url, filename in temp_download_list:
        save_path = os.path.join(folder_path, filename)

        try:
            r = requests.get(url, timeout=15)
            if r.status_code == 200:
                with open(save_path, "wb") as f:
                    f.write(r.content)
                saved_files.append(save_path)
                print(f"   ✔ {filename} tersimpan")
            else:
                print(f"   ✖ Gagal ({r.status_code}): {url}")

        except Exception as e:
            print(f"   ❌ Error download {url}: {e}")

    if not saved_files:
        print("⚠ Tidak ada gambar berhasil didownload. PPT dihentikan.")
        return

    # === 5) Buat PPT ===
    print("\n=== 5) Membuat PPT ===")

    ppt_folder = r"C:\Users\robis\Downloads\JASTIPDIES\PEPETE"
    os.makedirs(ppt_folder, exist_ok=True)

    ppt_path = os.path.join(ppt_folder, f"{folder_name}.pptx")

    autoppt.create_ppt(folder_path, ppt_path)

    print(f"\n🎉 SELESAI — PPT berada di: {ppt_path}")


if __name__ == "__main__":
    main()
