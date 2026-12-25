"""按清单下载论文原文。只用 Python 标准库，文件已存在时仅做校验。"""
from pathlib import Path
import argparse
import csv
import hashlib
import sys
import urllib.request
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
ALLOWED = {"arxiv.org", "openaccess.thecvf.com", "assembly-101.github.io"}


def fetch(row, check_only):
    dest = (ROOT / row["file"]).resolve()
    if (ROOT / "papers").resolve() not in dest.parents or dest.suffix != ".pdf":
        raise ValueError("PDF 路径不正确")
    if dest.exists():
        payload = dest.read_bytes()
        label = "已验证"
    elif check_only:
        raise FileNotFoundError("本地缺少 PDF")
    else:
        url = row["pdf"]
        parsed = urlsplit(url)
        if parsed.scheme != "https" or parsed.hostname not in ALLOWED:
            raise ValueError("来源不在清单支持范围内")
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; Action-Recognition-30/1.0)"})
        with urllib.request.urlopen(req, timeout=75) as response:
            payload = response.read(96 * 1024 * 1024)
        label = "已下载"
    if not payload.startswith(b"%PDF") or hashlib.sha256(payload).hexdigest() != row["sha256"]:
        raise ValueError("文件与笔记引用版本不同，请核对原文版本。未覆盖本地文件")
    if label == "已下载":
        dest.parent.mkdir(exist_ok=True, parents=True)
        with dest.open("xb") as stream:
            stream.write(payload)
    return label


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="只检查本地文件，不访问网络")
    parser.add_argument("--id", help="仅检查或下载一个编号，例如 12")
    args = parser.parse_args()
    with (ROOT / "papers.csv").open(encoding="utf-8-sig", newline="") as stream:
        rows = [row for row in csv.DictReader(stream) if not args.id or row["id"] == args.id.zfill(2)]
    if not rows:
        parser.error("没有这个编号")
    ok = 0
    for row in rows:
        try:
            result = fetch(row, args.check)
            ok += 1
        except (OSError, ValueError) as error:
            result = str(error)
        print(row["id"], row["model"], result)
    print(f"文件与清单一致 {ok}/{len(rows)}")
    return int(ok != len(rows))


if __name__ == "__main__":
    sys.exit(main())
