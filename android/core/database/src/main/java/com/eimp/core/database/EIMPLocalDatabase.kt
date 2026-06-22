package com.eimp.core.database

import androidx.room.Database
import androidx.room.RoomDatabase
import androidx.room.TypeConverters
import com.eimp.core.database.dao.InspectionRecordDao
import com.eimp.core.database.dao.PendingSyncDao
import com.eimp.core.database.entity.LocalInspectionRecord
import com.eimp.core.database.entity.PendingSync

@Database(
    entities = [LocalInspectionRecord::class, PendingSync::class],
    version = 1,
    exportSchema = false,
)
@TypeConverters(Converters::class)
abstract class EIMPLocalDatabase : RoomDatabase() {
    abstract fun inspectionRecordDao(): InspectionRecordDao
    abstract fun pendingSyncDao(): PendingSyncDao

    companion object {
        const val DATABASE_NAME = "eimp-database"
    }
}
