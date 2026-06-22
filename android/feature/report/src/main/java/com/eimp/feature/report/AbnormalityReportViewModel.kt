package com.eimp.feature.report

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import javax.inject.Inject

enum class AbnormalType(val label: String) {
    EQUIPMENT_FAULT("设备故障"),
    SAFETY_HAZARD("安全隐患"),
    ENVIRONMENT_ISSUE("环境问题"),
    QUALITY_ISSUE("质量问题"),
    OTHER("其他"),
}

enum class SeverityLevel(val label: String) {
    LOW("低"),
    MEDIUM("中"),
    HIGH("高"),
    URGENT("紧急"),
}

data class AbnormalityReportUiState(
    val isSubmitting: Boolean = false,
    val equipmentCode: String = "",
    val equipmentName: String = "",
    val abnormalType: AbnormalType? = null,
    val severity: SeverityLevel? = null,
    val title: String = "",
    val description: String = "",
    val photos: List<String> = emptyList(),
    val error: String? = null,
    val submitSuccess: Boolean = false,
)

@HiltViewModel
class AbnormalityReportViewModel @Inject constructor() : ViewModel() {

    private val _uiState = MutableStateFlow(AbnormalityReportUiState())
    val uiState = _uiState.asStateFlow()

    fun loadEquipmentInfo(equipmentId: String) {
        _uiState.update {
            it.copy(
                equipmentCode = equipmentId,
                equipmentName = "设备 $equipmentId"
            )
        }
    }

    fun updateAbnormalType(type: AbnormalType) {
        _uiState.update { it.copy(abnormalType = type) }
    }

    fun updateSeverity(level: SeverityLevel) {
        _uiState.update { it.copy(severity = level) }
    }

    fun updateTitle(title: String) {
        _uiState.update { it.copy(title = title) }
    }

    fun updateDescription(description: String) {
        _uiState.update { it.copy(description = description) }
    }

    fun addPhoto(path: String) {
        val current = _uiState.value.photos
        if (current.size < 5) {
            _uiState.update { it.copy(photos = it.photos + path) }
        }
    }

    fun removePhoto(path: String) {
        _uiState.update { it.copy(photos = it.photos - path) }
    }

    fun submitReport() {
        viewModelScope.launch {
            val state = _uiState.value
            if (state.abnormalType == null) {
                _uiState.update { it.copy(error = "请选择异常类型") }
                return@launch
            }
            if (state.severity == null) {
                _uiState.update { it.copy(error = "请选择严重程度") }
                return@launch
            }
            if (state.title.isBlank()) {
                _uiState.update { it.copy(error = "请输入标题") }
                return@launch
            }

            _uiState.update { it.copy(isSubmitting = true, error = null) }
            try {
                kotlinx.coroutines.delay(1500)
                _uiState.update { it.copy(isSubmitting = false, submitSuccess = true) }
            } catch (e: Exception) {
                _uiState.update { it.copy(isSubmitting = false, error = e.message) }
            }
        }
    }

    fun clearError() {
        _uiState.update { it.copy(error = null) }
    }
}
