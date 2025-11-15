# penghilang.py
import re
import os

def clean_links(input_file, output_file, verbose=True):
    if not os.path.exists(input_file):
        raise FileNotFoundError(f"File input tidak ditemukan: {input_file}")

    url_pattern = re.compile(r"https?://[^\s\"'<>]+", re.IGNORECASE)

    cleaned = []
    seen = set()

    with open(input_file, "r", encoding="utf-8") as f:
        text = f.read()

    # Ambil semua URL mentah
    candidates = url_pattern.findall(text)

    for u in candidates:
        u = u.rstrip('>,;)"\'')  # buang karakter sisa
        u = u.strip()
        if not u:
            continue

        # Hilangkan parameter setelah ?
        u = u.split("?")[0]

        if u not in seen:
            seen.add(u)
            cleaned.append(u)

    with open(output_file, "w", encoding="utf-8") as f:
        for url in cleaned:
            f.write(url + "\n")

    if verbose:
        print(f"[penghilang] {len(cleaned)} link bersih disimpan ke: {output_file}")

    return cleaned


if __name__ == "__main__":
    input_file = r"C:\Users\robis\PycharmProjects\download_coach.py\links.txt"
    output_file = r"C:\Users\robis\PycharmProjects\download_coach.py\linksBersih.txt"
    clean_links(input_file, output_file)
