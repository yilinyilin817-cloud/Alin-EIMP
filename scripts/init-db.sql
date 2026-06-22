-- ============================================================
-- EIMP 设备点检管理平台 - 数据库初始化脚本
-- 数据库: MySQL 8.0+
-- 创建时间: 2025-06-16
-- ============================================================

CREATE DATABASE IF NOT EXISTS eimp DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE eimp;

-- ============================================================
-- 1. 用户与组织
-- ============================================================
CREATE TABLE IF NOT EXISTS departments (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    code VARCHAR(50) UNIQUE,
    parent_id BIGINT DEFAULT NULL,
    manager_id BIGINT DEFAULT NULL,
    description VARCHAR(500),
    sort_order INT DEFAULT 0,
    is_active TINYINT(1) DEFAULT 1,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_parent_id (parent_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS users (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100),
    phone VARCHAR(20),
    password_hash VARCHAR(255) NOT NULL,
    salt VARCHAR(64),
    full_name VARCHAR(50),
    department_id BIGINT,
    role VARCHAR(20) DEFAULT 'inspector',
    status VARCHAR(20) DEFAULT 'active',
    last_login_at DATETIME,
    last_login_ip VARCHAR(50),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    deleted_at DATETIME,
    INDEX idx_username (username),
    INDEX idx_department_id (department_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================================
-- 2. 设备管理
-- ============================================================
CREATE TABLE IF NOT EXISTS equipment_categories (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    code VARCHAR(50) UNIQUE,
    parent_id BIGINT,
    description VARCHAR(500),
    sort_order INT DEFAULT 0,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS equipment (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    code VARCHAR(50) NOT NULL UNIQUE,
    name VARCHAR(100) NOT NULL,
    category_id BIGINT NOT NULL,
    department_id BIGINT,
    location VARCHAR(200),
    model VARCHAR(100),
    manufacturer VARCHAR(100),
    status VARCHAR(20) DEFAULT 'normal',
    importance_level VARCHAR(5) DEFAULT 'C',
    qrcode_url VARCHAR(500),
    photo_urls JSON DEFAULT NULL,
    description VARCHAR(500),
    created_by BIGINT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    deleted_at DATETIME,
    INDEX idx_code (code),
    INDEX idx_status (status),
    INDEX idx_category_id (category_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================================
-- 3. 点检计划与任务
-- ============================================================
CREATE TABLE IF NOT EXISTS inspection_plans (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description VARCHAR(500),
    plan_type VARCHAR(20) NOT NULL,
    equipment_ids JSON DEFAULT NULL,
    check_item_ids JSON DEFAULT NULL,
    inspectors JSON DEFAULT NULL,
    start_date DATE NOT NULL,
    end_date DATE,
    frequency JSON DEFAULT NULL,
    status VARCHAR(20) DEFAULT 'draft',
    created_by BIGINT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    deleted_at DATETIME,
    INDEX idx_status (status),
    INDEX idx_plan_type (plan_type)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS inspection_tasks (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    plan_id BIGINT,
    equipment_id BIGINT NOT NULL,
    assigned_to BIGINT NOT NULL,
    scheduled_date DATETIME NOT NULL,
    scheduled_time_start DATETIME,
    status VARCHAR(20) DEFAULT 'pending',
    priority VARCHAR(20) DEFAULT 'normal',
    started_at DATETIME,
    completed_at DATETIME,
    location_lat DECIMAL(10, 7),
    location_lng DECIMAL(10, 7),
    notes VARCHAR(500),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    deleted_at DATETIME,
    INDEX idx_assigned_to (assigned_to),
    INDEX idx_equipment_id (equipment_id),
    INDEX idx_status (status),
    INDEX idx_scheduled_date (scheduled_date)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS inspection_records (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    task_id BIGINT NOT NULL,
    equipment_id BIGINT NOT NULL,
    inspector_id BIGINT NOT NULL,
    check_results JSON DEFAULT NULL,
    abnormal_items JSON DEFAULT NULL,
    photo_urls JSON DEFAULT NULL,
    notes VARCHAR(500),
    is_normal TINYINT(1) DEFAULT 1,
    sync_status VARCHAR(20) DEFAULT 'synced',
    submitted_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_task_id (task_id),
    INDEX idx_equipment_id (equipment_id),
    INDEX idx_inspector_id (inspector_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================================
-- 4. 异常上报与维修工单
-- ============================================================
CREATE TABLE IF NOT EXISTS abnormality_reports (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    record_id BIGINT,
    equipment_id BIGINT NOT NULL,
    reported_by BIGINT NOT NULL,
    abnormal_type VARCHAR(50) NOT NULL,
    severity VARCHAR(20) DEFAULT 'medium',
    title VARCHAR(200) NOT NULL,
    description VARCHAR(1000) NOT NULL,
    photo_urls JSON DEFAULT NULL,
    status VARCHAR(20) DEFAULT 'reported',
    assigned_to BIGINT,
    repair_order_id BIGINT,
    resolution VARCHAR(1000),
    resolved_at DATETIME,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    deleted_at DATETIME,
    INDEX idx_equipment_id (equipment_id),
    INDEX idx_status (status),
    INDEX idx_severity (severity)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS repair_orders (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    order_no VARCHAR(50) NOT NULL UNIQUE,
    abnormality_id BIGINT,
    equipment_id BIGINT NOT NULL,
    title VARCHAR(200) NOT NULL,
    description VARCHAR(1000),
    priority VARCHAR(20) DEFAULT 'normal',
    status VARCHAR(20) DEFAULT 'pending',
    created_by BIGINT NOT NULL,
    assigned_to BIGINT,
    assigned_at DATETIME,
    started_at DATETIME,
    completed_at DATETIME,
    materials_used JSON DEFAULT NULL,
    total_cost DECIMAL(10, 2) DEFAULT 0,
    solution VARCHAR(1000),
    before_photos JSON DEFAULT NULL,
    after_photos JSON DEFAULT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    deleted_at DATETIME,
    INDEX idx_order_no (order_no),
    INDEX idx_equipment_id (equipment_id),
    INDEX idx_status (status),
    INDEX idx_priority (priority)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================================
-- 5. 通知系统
-- ============================================================
CREATE TABLE IF NOT EXISTS notifications (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    user_id BIGINT NOT NULL,
    type VARCHAR(50) NOT NULL,
    level VARCHAR(20) DEFAULT 'info',
    title VARCHAR(200) NOT NULL,
    content VARCHAR(500),
    data JSON DEFAULT NULL,
    is_read TINYINT(1) DEFAULT 0,
    read_at DATETIME,
    sent_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_user_id (user_id),
    INDEX idx_user_read (user_id, is_read)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- ============================================================
-- 初始数据
-- ============================================================
INSERT INTO departments (name, code) VALUES ('设备部', 'dept_001');
INSERT INTO departments (name, code) VALUES ('生产部', 'dept_002');

INSERT INTO users (username, password_hash, salt, full_name, department_id, role, status)
VALUES (
    'admin',
    'c6e078ce89c83d612f4f6e3e2b4f3d65d7a93f1d694a77d195e0c6d3a8e7b1d1',
    'eimp-salt-0001',
    '系统管理员',
    1,
    'admin',
    'active'
);

INSERT INTO equipment_categories (name, code) VALUES ('空压机', 'air_compressor');
INSERT INTO equipment_categories (name, code) VALUES ('泵类', 'pump');
INSERT INTO equipment_categories (name, code) VALUES ('电气设备', 'electrical');
INSERT INTO equipment_categories (name, code) VALUES ('输送机', 'conveyor');

INSERT INTO equipment (code, name, category_id, location, status, importance_level, created_by)
VALUES ('EQ-001', '一号车间空压机A', 1, 'A车间-东侧', 'normal', 'A', 1);
INSERT INTO equipment (code, name, category_id, location, status, importance_level, created_by)
VALUES ('EQ-002', '一号车间空压机B', 1, 'A车间-东侧', 'normal', 'A', 1);
INSERT INTO equipment (code, name, category_id, location, status, importance_level, created_by)
VALUES ('EQ-003', '冷却水泵', 2, 'B车间-循环水系统', 'normal', 'B', 1);
INSERT INTO equipment (code, name, category_id, location, status, importance_level, created_by)
VALUES ('EQ-004', '配电柜-01', 3, '配电室', 'normal', 'A', 1);
INSERT INTO equipment (code, name, category_id, location, status, importance_level, created_by)
VALUES ('EQ-005', '主输送机', 4, 'C车间-中部', 'normal', 'B', 1);

INSERT INTO inspection_plans (name, plan_type, equipment_ids, start_date, status, created_by)
VALUES ('日常点检-空压机', 'daily', '[1,2]', CURDATE(), 'active', 1);
INSERT INTO inspection_plans (name, plan_type, equipment_ids, start_date, status, created_by)
VALUES ('周检-冷却系统', 'weekly', '[3]', CURDATE(), 'active', 1);
INSERT INTO inspection_plans (name, plan_type, equipment_ids, start_date, status, created_by)
VALUES ('月检-电气设备', 'monthly', '[4,5]', CURDATE(), 'active', 1);

INSERT INTO notifications (user_id, type, level, title, content) VALUES
(1, 'system', 'info', '欢迎使用 EIMP', '您已成功登录系统，祝您工作顺利！'),
(1, 'task', 'info', '今日有3个待处理任务', '请及时处理今日的点检任务。');
