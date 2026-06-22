from csv import DictReader
import sys
from pathlib import Path
from typing import Any
import multiprocessing
from itertools import zip_longest

from teilnahmebescheinigungen.Certification import Certification


def generate_certification_pdf(request: dict[str, Any], out_dir: Path) -> None:
    certification = Certification.from_dict(request)

    with (out_dir / f"{certification.file_name_stem}.pdf").open("wb") as f:
        # If you wanted to sign the PDF, you could call sign_pdf(...) on the PDF and write the result of that to the file
        f.write(certification.pdf())


def main() -> None:
    generation_requests = DictReader(sys.stdin)
    out_dir = Path(sys.argv[1])
    out_dir.mkdir(exist_ok=True)

    with multiprocessing.Pool() as pool:
        pool.starmap(
            generate_certification_pdf,
            zip_longest(generation_requests, (), fillvalue=out_dir),
        )

    for request in generation_requests:
        generate_certification_pdf(request, out_dir)


if __name__ == "__main__":
    main()
