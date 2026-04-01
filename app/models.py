from sqlalchemy import JSON
from sqlalchemy.dialects.postgresql import JSONB

from .extensions import db


class SentData(db.Model):
    __tablename__ = "dynamic_inputs"

    id = db.Column(db.Integer, primary_key=True)
    data = db.Column(JSON().with_variant(JSONB, "postgresql"), nullable=False)
