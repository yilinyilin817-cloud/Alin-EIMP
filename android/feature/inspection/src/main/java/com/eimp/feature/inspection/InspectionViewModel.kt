package com.eimp.feature.inspection

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.eimp.data.network.response.InspectionTaskResponse
import com.eimp.domain.usecase.GetInspectionTasksUseCase
import dagger.hilt.android.lifecycle.ViewModelInject
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.launch

class InspectionViewModel @ViewModelInject constructor(
    private val getTasksUseCase: GetInspectionTasksUseCase,
) : ViewModel() {

    private val _tasks = MutableStateFlow<List<InspectionTaskResponse>>(emptyList())
    val tasks = _tasks.asStateFlow()

    private val _isLoading = MutableStateFlow(false)
    val isLoading = _isLoading.asStateFlow()

    fun loadTasks(token: String) {
        viewModelScope.launch {
            _isLoading.value = true
            try {
                val result = getTasksUseCase(token)
                _tasks.value = result
            } finally {
                _isLoading.value = false
            }
        }
    }
}