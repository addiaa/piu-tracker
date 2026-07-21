from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from .database import Base


class Song(Base):
    __tablename__ = "songs"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    artist = Column(String, nullable=False)

    charts = relationship("Chart", back_populates="song", cascade="all, delete-orphan")


class Chart(Base):
    __tablename__ = "charts"

    id = Column(Integer, primary_key=True)
    song_id = Column(Integer, ForeignKey("songs.id"), nullable=False)
    chart_type = Column(String, nullable=False)  # "single" or "double"
    difficulty_number = Column(Integer, nullable=False)

    song = relationship("Song", back_populates="charts")
    attempts = relationship("Attempt", back_populates="chart", cascade="all, delete-orphan")
    setlist_items = relationship("SetListItem", back_populates="chart", cascade="all, delete-orphan")

    __table_args__ = (
        # same song can't have two identical charts (e.g. two "single 20"s)
        UniqueConstraint("song_id", "chart_type", "difficulty_number", name="uq_chart_identity"),
    )


class Attempt(Base):
    __tablename__ = "attempts"

    id = Column(Integer, primary_key=True)
    chart_id = Column(Integer, ForeignKey("charts.id"), nullable=False)
    score = Column(Integer, nullable=False)
    grade = Column(String, nullable=True)
    date_played = Column(Date, nullable=False)

    chart = relationship("Chart", back_populates="attempts")


class SetList(Base):
    __tablename__ = "setlists"

    id = Column(Integer, primary_key=True)
    # hardcoded to a single user for now (see note in README) — column exists
    # so adding real auth later doesn't require a schema migration for ownership.
    user_id = Column(Integer, nullable=False, default=1)
    name = Column(String, nullable=False)

    items = relationship(
        "SetListItem",
        back_populates="setlist",
        cascade="all, delete-orphan",
        order_by="SetListItem.order_index",
    )


class SetListItem(Base):
    __tablename__ = "setlist_items"

    id = Column(Integer, primary_key=True)
    setlist_id = Column(Integer, ForeignKey("setlists.id"), nullable=False)
    chart_id = Column(Integer, ForeignKey("charts.id"), nullable=False)
    order_index = Column(Integer, nullable=False)  # position of this chart within the setlist

    setlist = relationship("SetList", back_populates="items")
    chart = relationship("Chart", back_populates="setlist_items")
