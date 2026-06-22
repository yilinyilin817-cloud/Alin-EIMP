package com.eimp.core.database.dao

import androidx.room.Dao
import androidx.room.Insert
import androidx.room.OnConflictStrategy
import androidx.room.Query
import androidx.room.Update
import com.eimp.core.database.entity.LocalInspectionRecord
import kotlinx.coroutines.flow.Flow

@Dao
interface InspectionRecordDao {
    @Query("SELECT * FROM inspection_records ORDER BY createdAt DESC")
    fun observeAll(): Flow<List<LocalInspectionRecord>>

    @Query("SELECT * FROM inspection_records WHERE syncStatus = :status ORDER BY createdAt DESC")
    fun observeByStatus(status: String): Flow<List<LocalInspectionRecord>>

    @Query("SELECT * FROM inspection_records WHERE syncStatus = :status ORDER BY createdAt DESC")
    suspend fun getByStatus(status: String): List<LocalInspectionRecord>

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insert(record: LocalInspectionRecord): Long

    @Update
    suspend fun update(record: LocalInspectionRecord)

    @Query("UPDATE inspection_records SET syncStatus = :status, syncedAt = :time WHERE id = :id")
    suspend fun markSynced(id: Long, status: String = "synced", time: Long = System.currentTimeMillis())

    @Query("SELECT COUNT(*) FROM inspection_records WHERE syncStatus = 'pending'")
    fun observePendingCount(): Flow<Int>
}
