package com.eimp.core.database.dao

import androidx.room.Dao
import androidx.room.Insert
import androidx.room.OnConflictStrategy
import androidx.room.Query
import androidx.room.Update
import com.eimp.core.database.entity.PendingSync
import kotlinx.coroutines.flow.Flow

@Dao
interface PendingSyncDao {
    @Query("SELECT * FROM pending_syncs WHERE status = 'pending' ORDER BY createdAt ASC")
    fun observePending(): Flow<List<PendingSync>>

    @Query("SELECT * FROM pending_syncs WHERE status = 'pending' ORDER BY createdAt ASC")
    suspend fun getPending(): List<PendingSync>

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insert(pending: PendingSync): Long

    @Update
    suspend fun update(pending: PendingSync)

    @Query("UPDATE pending_syncs SET status = 'synced' WHERE id = :id")
    suspend fun markSynced(id: Long)

    @Query("UPDATE pending_syncs SET status = 'failed', lastError = :error, retryCount = retryCount + 1 WHERE id = :id")
    suspend fun markFailed(id: Long, error: String)
}
