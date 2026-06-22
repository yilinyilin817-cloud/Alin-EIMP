package com.eimp.domain.repository

interface InspectionRepository {
    suspend fun getTasks(token: String, status: String?): List<com.eimp.data.network.response.InspectionTaskResponse>
    suspend fun completeTask(token: String, taskId: Long)
}