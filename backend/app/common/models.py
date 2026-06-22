from datetime import datetime
from sqlalchemy import String, DateTime, Enum, ForeignKey, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String(50), unique=True)
    email: Mapped[str | None] = mapped_column(String(100), unique=True)
    phone: Mapped[str | None] = mapped_column(String(20))
    password_hash: Mapped[str] = mapped_column(String(255))
    salt: Mapped[str] = mapped_column(String(64))
    full_name: Mapped[str | None] = mapped_column(String(50))
    department_id: Mapped[int | None] = mapped_column(ForeignKey("departments.id"))
    role: Mapped[str] = mapped_column(String(20), default="inspector")
    status: Mapped[str] = mapped_column(Enum("active", "disabled", "locked"), default="active")
    last_login_at: Mapped[datetime | None] = mapped_column(DateTime)
    last_login_ip: Mapped[str | None] = mapped_column(String(50))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime)

    def __repr__(self):
        return f"<User(id={self.id}, username={self.username})>"


class Department(Base):
    __tablename__ = "departments"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100))
    code: Mapped[str | None] = mapped_column(String(50), unique=True)
    parent_id: Mapped[int | None] = mapped_column(ForeignKey("departments.id"))
    manager_id: Mapped[int | None] = mapped_column(ForeignKey("users.id"))
    description: Mapped[str | None] = mapped_column(String(500))
    sort_order: Mapped[int] = mapped_column(default=0)
    is_active: Mapped[bool] = mapped_column(default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime)


class Equipment(Base):
    __tablename__ = "equipment"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    code: Mapped[str] = mapped_column(String(50), unique=True)
    name: Mapped[str] = mapped_column(String(100))
    category_id: Mapped[int] = mapped_column(ForeignKey("equipment_categories.id"))
    department_id: Mapped[int | None] = mapped_column(ForeignKey("departments.id"))
    location: Mapped[str | None] = mapped_column(String(200))
    model: Mapped[str | None] = mapped_column(String(100))
    manufacturer: Mapped[str | None] = mapped_column(String(100))
    status: Mapped[str] = mapped_column(Enum("normal", "idle", "maintenance", "fault", "scrapped"), default="normal")
    importance_level: Mapped[str] = mapped_column(Enum("A", "B", "C", "D"), default="C")
    qrcode_url: Mapped[str | None] = mapped_column(String(500))
    photo_urls: Mapped[list] = mapped_column(JSON, default=[])
    description: Mapped[str | None] = mapped_column(String(500))
    created_by: Mapped[int] = mapped_column(ForeignKey("users.id"))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime)


class EquipmentCategory(Base):
    __tablename__ = "equipment_categories"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100))
    code: Mapped[str | None] = mapped_column(String(50), unique=True)
    parent_id: Mapped[int | None] = mapped_column(ForeignKey("equipment_categories.id"))
    description: Mapped[str | None] = mapped_column(String(500))
    sort_order: Mapped[int] = mapped_column(default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime)


class InspectionPlan(Base):
    __tablename__ = "inspection_plans"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100))
    description: Mapped[str | None] = mapped_column(String(500))
    plan_type: Mapped[str] = mapped_column(Enum("daily", "weekly", "monthly", "custom", "temporary"))
    equipment_ids: Mapped[list] = mapped_column(JSON)
    check_item_ids: Mapped[list] = mapped_column(JSON)
    inspectors: Mapped[list] = mapped_column(JSON)
    start_date: Mapped[datetime] = mapped_column(DateTime)
    end_date: Mapped[datetime | None] = mapped_column(DateTime)
    frequency: Mapped[dict | None] = mapped_column(JSON)
    status: Mapped[str] = mapped_column(Enum("draft", "active", "paused", "completed", "expired"), default="draft")
    created_by: Mapped[int] = mapped_column(ForeignKey("users.id"))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime)


class InspectionTask(Base):
    __tablename__ = "inspection_tasks"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    plan_id: Mapped[int | None] = mapped_column(ForeignKey("inspection_plans.id"))
    equipment_id: Mapped[int] = mapped_column(ForeignKey("equipment.id"))
    assigned_to: Mapped[int] = mapped_column(ForeignKey("users.id"))
    scheduled_date: Mapped[datetime] = mapped_column(DateTime)
    scheduled_time_start: Mapped[datetime | None] = mapped_column(DateTime)
    status: Mapped[str] = mapped_column(Enum("pending", "in_progress", "completed", "overdue", "skipped", "cancelled"), default="pending")
    priority: Mapped[str] = mapped_column(Enum("low", "normal", "high", "urgent"), default="normal")
    started_at: Mapped[datetime | None] = mapped_column(DateTime)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime)
    location_lat: Mapped[float | None] = mapped_column()
    location_lng: Mapped[float | None] = mapped_column()
    notes: Mapped[str | None] = mapped_column(String(500))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime)


class InspectionRecord(Base):
    __tablename__ = "inspection_records"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    task_id: Mapped[int] = mapped_column(ForeignKey("inspection_tasks.id"))
    equipment_id: Mapped[int] = mapped_column(ForeignKey("equipment.id"))
    inspector_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    check_results: Mapped[list] = mapped_column(JSON)
    abnormal_items: Mapped[list | None] = mapped_column(JSON)
    photo_urls: Mapped[list] = mapped_column(JSON, default=[])
    notes: Mapped[str | None] = mapped_column(String(500))
    is_normal: Mapped[bool] = mapped_column(default=True)
    sync_status: Mapped[str] = mapped_column(Enum("synced", "pending", "failed"), default="synced")
    submitted_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class AbnormalityReport(Base):
    __tablename__ = "abnormality_reports"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    record_id: Mapped[int | None] = mapped_column(ForeignKey("inspection_records.id"))
    equipment_id: Mapped[int] = mapped_column(ForeignKey("equipment.id"))
    reported_by: Mapped[int] = mapped_column(ForeignKey("users.id"))
    abnormal_type: Mapped[str] = mapped_column(Enum("equipment", "safety", "environmental", "quality", "other"))
    severity: Mapped[str] = mapped_column(Enum("low", "medium", "high", "critical"), default="medium")
    title: Mapped[str] = mapped_column(String(200))
    description: Mapped[str] = mapped_column(String(1000))
    photo_urls: Mapped[list] = mapped_column(JSON, default=[])
    status: Mapped[str] = mapped_column(Enum("reported", "acknowledged", "assigned", "processing", "resolved", "closed", "rejected"), default="reported")
    assigned_to: Mapped[int | None] = mapped_column(ForeignKey("users.id"))
    repair_order_id: Mapped[int | None] = mapped_column(ForeignKey("repair_orders.id"))
    resolution: Mapped[str | None] = mapped_column(String(1000))
    resolved_at: Mapped[datetime | None] = mapped_column(DateTime)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime)


class RepairOrder(Base):
    __tablename__ = "repair_orders"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    order_no: Mapped[str] = mapped_column(String(50), unique=True)
    abnormality_id: Mapped[int | None] = mapped_column(ForeignKey("abnormality_reports.id"))
    equipment_id: Mapped[int] = mapped_column(ForeignKey("equipment.id"))
    title: Mapped[str] = mapped_column(String(200))
    description: Mapped[str | None] = mapped_column(String(1000))
    priority: Mapped[str] = mapped_column(Enum("low", "normal", "high", "urgent"), default="normal")
    status: Mapped[str] = mapped_column(Enum("draft", "pending", "assigned", "accepted", "in_progress", "paused", "completed", "cancelled"), default="pending")
    created_by: Mapped[int] = mapped_column(ForeignKey("users.id"))
    assigned_to: Mapped[int | None] = mapped_column(ForeignKey("users.id"))
    assigned_at: Mapped[datetime | None] = mapped_column(DateTime)
    started_at: Mapped[datetime | None] = mapped_column(DateTime)
    completed_at: Mapped[datetime | None] = mapped_column(DateTime)
    materials_used: Mapped[list] = mapped_column(JSON, default=[])
    total_cost: Mapped[float] = mapped_column(default=0)
    solution: Mapped[str | None] = mapped_column(String(1000))
    before_photos: Mapped[list] = mapped_column(JSON, default=[])
    after_photos: Mapped[list] = mapped_column(JSON, default=[])
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime)


class Notification(Base):
    __tablename__ = "notifications"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    type: Mapped[str] = mapped_column(Enum("task", "task_reminder", "abnormal", "repair", "system", "announcement"))
    level: Mapped[str] = mapped_column(Enum("info", "warning", "urgent"), default="info")
    title: Mapped[str] = mapped_column(String(200))
    content: Mapped[str | None] = mapped_column(String(500))
    data: Mapped[dict | None] = mapped_column(JSON)
    is_read: Mapped[bool] = mapped_column(default=False)
    read_at: Mapped[datetime | None] = mapped_column(DateTime)
    sent_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    expires_at: Mapped[datetime | None] = mapped_column(DateTime)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)