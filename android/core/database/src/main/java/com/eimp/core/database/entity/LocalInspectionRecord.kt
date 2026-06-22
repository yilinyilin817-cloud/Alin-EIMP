package com.eimp.core.database.entity

import androidx.room.Entity
import androidx.room.PrimaryKey

@Entity(tableName = "inspection_records")
data class LocalInspectionRecord(
    @PrimaryKey(autoGenerate = true) val id: Long = 0,
    val taskId: Long,
    val equipmentId: Long,
    val equipmentCode: String,
    val inspector: String,
    val checkItemsJson: String,
    val notes: String? = null,
    val photoUrls: String? = null,
    val createdAt: Long = System.currentTimeMillis(),
    val syncStatus: String = "pending",
    val syncedAt: Long? = null,
    val isAbnormal: Boolean = false,
)
