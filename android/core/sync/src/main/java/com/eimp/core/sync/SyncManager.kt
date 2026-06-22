package com.eimp.core.sync

import android.content.Context
import androidx.hilt.work.HiltWorkerFactory
import androidx.work.Configuration
import androidx.work.ExistingWorkPolicy
import androidx.work.WorkManager
import androidx.work.workDataOf
import androidx.work.PeriodicWorkRequestBuilder
import com.eimp.core.sync.workers.InspectionSyncWorker
import dagger.hilt.android.qualifiers.ApplicationContext
import java.util.concurrent.TimeUnit
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class SyncManager @Inject constructor(
    @ApplicationContext private val context: Context,
) {

    private val workManager: WorkManager get() = WorkManager.getInstance(context)

    fun schedulePeriodicSync() {
        val request = PeriodicWorkRequestBuilder<InspectionSyncWorker>(
            15, TimeUnit.MINUTES,
        ).build()
        workManager.enqueueUniqueWork(
            INSPECTION_SYNC_WORK,
            ExistingWorkPolicy.KEEP,
            request,
        )
    }

    fun triggerImmediateSync() {
        val request = PeriodicWorkRequestBuilder<InspectionSyncWorker>(
            15, TimeUnit.MINUTES,
        ).setInputData(workDataOf(PARAM_IMMEDIATE to true)).build()
        workManager.enqueueUniqueWork(
            INSPECTION_SYNC_WORK,
            ExistingWorkPolicy.REPLACE,
            request,
        )
    }

    companion object {
        const val INSPECTION_SYNC_WORK = "inspection-sync-work"
        const val PARAM_IMMEDIATE = "immediate"
    }
}
