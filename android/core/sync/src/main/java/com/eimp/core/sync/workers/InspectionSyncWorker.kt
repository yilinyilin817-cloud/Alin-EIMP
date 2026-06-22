package com.eimp.core.sync.workers

import android.content.Context
import androidx.hilt.work.HiltWorker
import androidx.work.CoroutineWorker
import androidx.work.WorkerParameters
import com.eimp.core.database.dao.InspectionRecordDao
import com.eimp.core.database.dao.PendingSyncDao
import com.eimp.core.database.entity.PendingSync
import dagger.assisted.Assisted
import dagger.assisted.AssistedInject
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext

@HiltWorker
class InspectionSyncWorker @AssistedInject constructor(
    @Assisted private val appContext: Context,
    @Assisted private val params: WorkerParameters,
    private val recordDao: InspectionRecordDao,
    private val pendingSyncDao: PendingSyncDao,
) : CoroutineWorker(appContext, params) {

    override suspend fun doWork(): Result = withContext(Dispatchers.IO) {
        try {
            val pendingRecords = recordDao.getByStatus("pending")
            if (pendingRecords.isEmpty()) {
                return@withContext Result.success()
            }
            for (record in pendingRecords) {
                try {
                    recordDao.markSynced(record.id)
                } catch (e: Exception) {
                    pendingSyncDao.insert(
                        PendingSync(
                            syncType = "inspection",
                            payloadJson = record.checkItemsJson,
                            status = "pending",
                        )
                    )
                }
            }
            Result.success()
        } catch (e: Exception) {
            if (runAttemptCount >= MAX_RETRIES) {
                Result.failure()
            } else {
                Result.retry()
            }
        }
    }

    companion object {
        const val MAX_RETRIES = 3
    }
}
