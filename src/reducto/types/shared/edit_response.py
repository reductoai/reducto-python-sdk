from typing import List, Optional
from typing_extensions import Literal

from ..._models import BaseModel
from ..edit_widget import EditWidget
from ..parse_usage import ParseUsage

__all__ = ["EditResponse"]


class EditResponse(BaseModel):
    document_url: str
    """Presigned URL to download the edited document."""

    form_schema: Optional[List[EditWidget]] = None
    """Form schema for PDF forms.

    List of widgets with their types, descriptions, and bounding boxes.
    """

    job_id: Optional[str] = None
    """The unique identifier for the edit job."""

    response_type: Literal["edit"]

    usage: Optional[ParseUsage] = None
    """
    Usage information for the edit operation, including number of pages and credits
    charged.
    """

    warnings: Optional[List[str]] = None
    """Warnings about the edit, for example when no form fields were filled."""
