package com.eimp.feature.inspection

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import javax.inject.Inject

data class CheckItemState(
    val id: Long,
    val name: String,
    val isPassed: Boolean? = null,
    val notes: String = "",
)

data class InspectionFormUiState(
    val isLoading: Boolean = false,
    val isSubmitting: Boolean = false,
    val equipmentCode: String = "",
    val equipmentName: String = "",
    val checkItems: List<CheckItemState> = emptyList(),
    val photos: List<String> = emptyList(),
    val overallNotes: String = "",
    val error: String? = null,
    val submitSuccess: Boolean = false,
)

@HiltViewModel
class InspectionFormViewModel @Inject constructor() : ViewModel() {

    private val _uiState = MutableStateFlow(InspectionFormUiState())
    val uiState = _uiState.asStateFlow()

    fun loadCheckItems(taskId: Long) {
        viewModelScope.launch {
            _uiState.update { it.copy(isLoading = true) }
            try {
                val items = listOf(
                    CheckItemState(id = 1, name = "设备外观检查"),
                    CheckItemState(id = 2, name = "运行状态检查"),
                    CheckItemState(id = 3, name = "安全防护检查"),
                    CheckItemState(id = 4, name = "清洁卫生检查"),
                    CheckItemState(id = 5, name = "润滑保养检查"),
                    CheckItemState(id = 6, name = "紧固件检查"),
                )
                _uiState.update {
                    it.copy(
                        isLoading = false,
                        checkItems = items,
                        equipmentCode = "EQ-$taskId",
                        equipmentName = "设备 #$taskId"
                    )
                }
            } catch (e: Exception) {
                _uiState.update {
                    it.copy(isLoading = false, error = e.message)
                }
            }
        }
    }

    fun updateCheckItemResult(itemId: Long, isPassed: Boolean) {
        _uiState.update { state ->
            state.copy(
                checkItems = state.checkItems.map {
                    if (it.id == itemId) it.copy(isPassed = isPassed) else it
                }
            )
        }
    }

    fun updateCheckItemNotes(itemId: Long, notes: String) {
        _uiState.update { state ->
            state.copy(
                checkItems = state.checkItems.map {
                    if (it.id == itemId) it.copy(notes = notes) else it
                }
            )
        }
    }

    fun addPhoto(path: String) {
        _uiState.update { it.copy(photos = it.photos + path) }
    }

    fun removePhoto(path: String) {
        _uiState.update { it.copy(photos = it.photos - path) }
    }

    fun updateOverallNotes(notes: String) {
        _uiState.update { it.copy(overallNotes = notes) }
    }

    fun submitInspection(taskId: Long) {
        viewModelScope.launch {
            _uiState.update { it.copy(isSubmitting = true, error = null) }
            try {
                kotlinx.coroutines.delay(1500)
                _uiState.update {
                    it.copy(isSubmitting = false, submitSuccess = true)
                }
            } catch (e: Exception) {
                _uiState.update {
                    it.copy(isSubmitting = false, error = e.message)
                }
            }
        }
    }

    fun clearError() {
        _uiState.update { it.copy(error = null) }
    }
}
