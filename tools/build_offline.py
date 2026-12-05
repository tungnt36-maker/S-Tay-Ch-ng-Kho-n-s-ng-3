#!/usr/bin/env python3
"""Xuất sổ tay thành MỘT file HTML offline (nhúng sẵn toàn bộ ảnh trong img/).

Cách dùng (chạy ở thư mục gốc repo):
    python3 tools/build_offline.py
    python3 tools/build_offline.py -o "So tay song 3.html"

Kết quả: một file .html mở thẳng bằng trình duyệt, không cần mạng,
không cần kèm thư mục img/. Không cần cài thêm thư viện nào.
"""
import argparse
import base64
import mimetypes
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG_RE = re.compile(r'(img/[A-Za-z0-9_\-]+\.(?:webp|png|jpe?g|gif|svg))(\?v=[0-9a-zA-Z]+)?')


def data_uri(path):
    mime = mimetypes.guess_type(path)[0] or "application/octet-stream"
    if path.endswith(".webp"):
        mime = "image/webp"
    with open(path, "rb") as f:
        return "data:%s;base64,%s" % (mime, base64.b64encode(f.read()).decode("ascii"))


def build(src_dir, out_path):
    with open(os.path.join(src_dir, "index.html"), encoding="utf-8") as f:
        html = f.read()

    missing = []

    def replace(m):
        p = os.path.join(src_dir, m.group(1))
        if not os.path.exists(p):
            missing.append(m.group(1))
            return m.group(0)
        return data_uri(p)

    html, count = IMG_RE.subn(replace, html)

    # Icon dùng khi lưu ra màn hình chính
    icon = os.path.join(src_dir, "icon-192.png")
    if os.path.exists(icon):
        html = html.replace('href="icon-192.png"', 'href="%s"' % data_uri(icon))

    # manifest.json không dùng được khi mở file trực tiếp (file://)
    html = html.replace('<link rel="manifest" href="manifest.json">', "")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)

    size_mb = os.path.getsize(out_path) / 1024 / 1024
    print("Đã nhúng %d ảnh -> %s (%.1f MB)" % (count, out_path, size_mb))
    if missing:
        print("Thiếu %d ảnh: %s" % (len(missing), ", ".join(sorted(set(missing))[:10])), file=sys.stderr)
        return 1
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("-s", "--src", default=ROOT, help="thư mục chứa index.html và img/ (mặc định: gốc repo)")
    ap.add_argument("-o", "--out", default=os.path.join(ROOT, "dist", "So-tay-chung-khoan-song-3-offline.html"),
                    help="file HTML xuất ra")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    sys.exit(build(args.src, args.out))


if __name__ == "__main__":
    main()
