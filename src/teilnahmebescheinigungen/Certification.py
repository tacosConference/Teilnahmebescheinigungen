import json
from dataclasses import dataclass
from functools import cached_property
from io import BytesIO
from typing import Any, Self, Literal

from pypdf import PdfWriter
from weasyprint import HTML, Document

from teilnahmebescheinigungen.jinja.templates import (
    templates_dir,
    get_and_fill_template,
)


@dataclass(frozen=True)
class Certification:
    """A certification of participation."""

    full_name: str
    contribution_title: str | None
    contribution_type: Literal["talk", "lightning talk", "workshop"] | None

    @property
    def file_name_stem(self) -> str:
        """
        Return the stem of the name of the file this certification could be saved as.
        """
        return "2026_TaCoS_Participation_" + self.full_name.replace(" ", "_")

    def html(self) -> str:
        template_name = "certification_of_participation"

        return get_and_fill_template(
            template_name,
            certification=self,
        )

    @cached_property
    def json(self) -> str:
        """Return the certification in JSON format.

        Note that JSON format means this actually returns a string (of the form '{"person": {"name": "..."}, ...}'.
        If you want the same thing, but as Python dict, use .to_dict() instead
        """
        return json.dumps(self.to_dict(), indent=4, ensure_ascii=False)

    def pdf(
        self,
        metadata_json_name: str = "tacos.json",
    ) -> bytes:
        """
        Return the bytes of a PDF version of the certification
        """
        raw_pdf = BytesIO(self._render().write_pdf())

        writer = PdfWriter(raw_pdf)
        writer.add_attachment(metadata_json_name, self.json.encode("utf-8"))

        final_pdf = BytesIO()
        writer.write(final_pdf)

        return final_pdf.getvalue()

    def _render(self) -> Document:
        """
        Render the certification to a WeasyPrint document (from which a PDF can be created).
        """
        return HTML(
            string=self.html(),
            base_url=templates_dir,
        ).render()

    def to_dict(self) -> dict[str, Any]:
        return {
            "fullName": self.full_name,
            "contribution": None if not self.contribution_title else {
                "title": self.contribution_title,
                "type": self.contribution_type
            }
        }

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> Self:
        contribution = d.get("contribution") or {}

        return cls(
            full_name=d["fullName"],
            contribution_title=contribution.get("title"),
            contribution_type=contribution.get("type"),
        )
