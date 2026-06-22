package com.eimp.data.repository

import com.eimp.data.network.EIMPApi
import com.eimp.data.network.response.InspectionTaskResponse
import com.eimp.data.network.response.UserResponse
import com.eimp.domain.model.User
import com.eimp.domain.repository.InspectionRepository
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import javax.inject.Inject

class InspectionRepositoryImpl @Inject constructor(
    private val api: EIMPApi,
) : InspectionRepository {

    override suspend fun getTasks(token: String, status: String?): List<InspectionTaskResponse> {
        return withContext(Dispatchers.IO) {
            val response = api.getTasks(token, status)
            response.data ?: emptyList()
        }
    }

    override suspend fun completeTask(token: String, taskId: Long) {
        withContext(Dispatchers.IO) {
            api.completeTask(token, taskId)
        }
    }
}