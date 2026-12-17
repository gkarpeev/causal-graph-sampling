"""Download, verify and extract the light-tunnel data of the causal chambers.

    python -I scripts/fetch_q1_chambers.py TARGET [--archive PATH]

TARGET must be a new or empty directory. The archive comes from ``URL``,
or from a copy given with --archive, and is checked against the size and
MD5 published on the dataset page and against the SHA-256 recorded here
before anything is read from it. Only the 59 CSV files of
``dagselect.chambers.EXPERIMENTS`` are extracted, into TARGET/<dataset>;
any other member stops the extraction. ``manifest.json`` there then
records the source, the licence and the sha256 of every file, and
``dagselect.chambers.read_experiments`` checks each file against it
before parsing.

Data: Gamella, Peters, Bühlmann, Nature Machine Intelligence 7(1),
107-118 (2025), doi:10.1038/s42256-024-00964-x; licence CC BY 4.0.
"""

import argparse
import hashlib
import shutil
import urllib.request
import zipfile
from pathlib import Path

from dagselect.chambers import CITATION, DATASET, EXPERIMENTS, write_manifest

URL = (
    "https://causalchamber.s3.eu-central-1.amazonaws.com/downloadables/"
    f"{DATASET}.zip"
)
PAGE = (
    "https://github.com/juangamella/causal-chamber/tree/main/datasets/"
    f"{DATASET}"
)
LICENCE = "CC BY 4.0"
# Size and MD5 as the dataset page states them; the SHA-256 was computed
# from an archive that matched both.
SIZE = 3_909_455
MD5 = "476664d024f88e8b7640998bb5e9ee33"
SHA256 = "8781960b5fff5d752f57566393d4b0f8706cac9b2cd2a3d3226442f17c7bab60"
CHUNK = 1 << 20
# The server answers within seconds; a stalled download should fail.
TIMEOUT_SECONDS = 60


def download(url, path, size):
    """Stream ``url`` into ``path``, refusing more than ``size`` bytes."""
    request = urllib.request.Request(url)
    received = 0
    with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as reply:
        with open(path, "wb") as stream:
            for chunk in iter(lambda: reply.read(CHUNK), b""):
                received += len(chunk)
                if received > size:
                    raise ValueError(f"{url} sends more than {size} bytes")
                stream.write(chunk)


def verify_archive(path, size=SIZE, md5=MD5, sha256=SHA256):
    """The archive's size, MD5 and SHA-256 must all be the expected ones."""
    found = Path(path).stat().st_size
    if found != size:
        raise ValueError(f"{path} has {found} bytes, expected {size}")
    digests = {"md5": hashlib.md5(), "sha256": hashlib.sha256()}
    with open(path, "rb") as stream:
        for chunk in iter(lambda: stream.read(CHUNK), b""):
            for digest in digests.values():
                digest.update(chunk)
    for name, expected in (("md5", md5), ("sha256", sha256)):
        value = digests[name].hexdigest()
        if value != expected:
            raise ValueError(f"{path}: {name} {value}, expected {expected}")


def extract(archive, directory, names):
    """Write the members ``<dataset>/<name>.csv`` of ``archive`` into
    ``directory``; any other member, a missing one or a link is an
    error. Paths come from ``names``, never from the archive."""
    wanted = {f"{DATASET}/{name}.csv": f"{name}.csv" for name in names}
    with zipfile.ZipFile(archive) as opened:
        members = {info.filename: info for info in opened.infolist()}
        strange = set(members) - set(wanted) - {f"{DATASET}/"}
        if strange:
            raise ValueError(f"{archive} holds unexpected {sorted(strange)}")
        missing = set(wanted) - set(members)
        if missing:
            raise ValueError(f"{archive} lacks {sorted(missing)}")
        for member, file in wanted.items():
            # The high bits of external_attr hold the Unix mode; 0o12 is
            # a symbolic link.
            if members[member].external_attr >> 28 == 0o12:
                raise ValueError(f"{member} is a link")
            with opened.open(member) as source:
                with open(directory / file, "wb") as target:
                    shutil.copyfileobj(source, target)


def fetch(target, archive=None):
    """Download (or copy), verify and extract into the empty ``target``;
    returns the directory of the extracted files."""
    target = Path(target)
    target.mkdir(parents=True, exist_ok=True)
    if any(target.iterdir()):
        raise ValueError(f"{target} is not empty")
    local = target / f"{DATASET}.zip"
    if archive is None:
        download(URL, local, SIZE)
    else:
        shutil.copyfile(archive, local)
    verify_archive(local)
    directory = target / DATASET
    directory.mkdir()
    extract(local, directory, EXPERIMENTS)
    write_manifest(
        directory,
        {
            "url": URL,
            "page": PAGE,
            "citation": CITATION,
            "licence": LICENCE,
            "archive_bytes": SIZE,
            "archive_md5": MD5,
            "archive_sha256": SHA256,
        },
    )
    return directory


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path)
    parser.add_argument("--archive", type=Path, default=None)
    arguments = parser.parse_args()
    directory = fetch(arguments.target, arguments.archive)
    print(f"{len(EXPERIMENTS)} files verified and extracted into {directory}")


if __name__ == "__main__":
    main()
