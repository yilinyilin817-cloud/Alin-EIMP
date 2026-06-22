package com.eimp.domain.usecase

import com.eimp.data.network.response.InspectionTaskResponse
import com.eimp.domain.repository.InspectionRepository
import javax.inject.Inject

class GetInspectionTasksUseCase @Inject constructor(
    private val repository: InspectionRepository,
) {
    suspend operator fun invoke(token: String, status: String? = null): List<InspectionTaskResponse> {
        return repository.getTasks(token, status)
    }
}