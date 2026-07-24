from pydantic import BaseModel


class ReportCreate(BaseModel):

    topic: str

    report: str

    status: str


class ReportResponse(ReportCreate):

    id: int

    class Config:

        from_attributes = True