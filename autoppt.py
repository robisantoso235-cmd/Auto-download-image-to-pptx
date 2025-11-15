# autoppt.py
from pptx import Presentation
from pptx.util import Inches
import os

def create_ppt(image_folder, ppt_path):
    prs = Presentation()
    blank_slide = prs.slide_layouts[6]  # slide kosong

    images = [
        f for f in os.listdir(image_folder)
        if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))
    ]

    if not images:
        print("[autoppt] Tidak ada gambar untuk dimasukkan ke PPT.")
        return

    for img in images:
        slide = prs.slides.add_slide(blank_slide)
        img_path = os.path.join(image_folder, img)
        slide.shapes.add_picture(img_path, Inches(1), Inches(1), Inches(7))

    prs.save(ppt_path)
    print(f"[autoppt] PPT selesai dibuat → {ppt_path}")
