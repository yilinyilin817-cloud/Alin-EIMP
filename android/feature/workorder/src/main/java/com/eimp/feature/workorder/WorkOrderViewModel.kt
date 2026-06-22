package com.eimp.feature.workorder

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import javax.inject.Inject

enum class WorkOrderStatus(val label: String) {
    PENDING("待处理"),
    IN_PROGRESS("处理中"),
    COMPLETED("已完成"),
}

enum class Priority(val label: String) {
    LOW("低"),
    MEDIUM("中"),
    HIGH("高"),
    URGENT("紧急"),
}

data class WorkOrderItem(
    val id: Long,
    val orderNumber: String,
    val equipmentName: String,
    val equipmentCode: String,
    val problemTitle: String,
    val problemDescription: String,
    val priority: Priority,
    val status: WorkOrderStatus,
    val createdAt: String,
    val timeline: List<TimelineEvent> = emptyList(),
    val solutionNotes: String = "",
)

data class TimelineEvent(
    val time: String,
    val description: String,
    val operator: String,
)

data class WorkOrderListUiState(
    val isLoading: Boolean = false,
    val selectedTab: Int = 0,
    val orders: List<WorkOrderItem> = emptyList(),
    val error: String? = null,
)

data class WorkOrderDetailUiState(
    val isLoading: Boolean = false,
    val order: WorkOrderItem? = null,
    val error: String? = null,
    val actionSuccess: Boolean = false,
)

@HiltViewModel
class WorkOrderViewModel @Inject constructor() : ViewModel() {

    private val _listState = MutableStateFlow(WorkOrderListUiState())
    val listState = _listState.asStateFlow()

    private val _detailState = MutableStateFlow(WorkOrderDetailUiState())
    val detailState = _detailState.asStateFlow()

    private val mockOrders = listOf(
        WorkOrderItem(
            id = 1,
            orderNumber = "WO-2024-001",
            equipmentName = "CNC铣床 A3",
            equipmentCode = "EQ-1001",
            problemTitle = "主轴异常振动",
            problemDescription = "设备运行过程中主轴出现明显振动，加工精度下降，需要检修。",
            priority = Priority.HIGH,
            status = WorkOrderStatus.PENDING,
            createdAt = "2024-06-15 09:30",
            timeline = listOf(
                TimelineEvent("2024-06-15 09:30", "工单创建", "系统"),
            )
        ),
        WorkOrderItem(
            id = 2,
            orderNumber = "WO-2024-002",
            equipmentName = "液压冲压机 B2",
            equipmentCode = "EQ-1002",
            problemTitle = "液压油泄漏",
            problemDescription = "液压系统管路接头处发现油液泄漏，存在安全隐患。",
            priority = Priority.URGENT,
            status = WorkOrderStatus.IN_PROGRESS,
            createdAt = "2024-06-14 14:20",
            timeline = listOf(
                TimelineEvent("2024-06-14 14:20", "工单创建", "系统"),
                TimelineEvent("2024-06-14 15:00", "工单已接取", "张工"),
                TimelineEvent("2024-06-14 15:30", "开始维修", "张工"),
            )
        ),
        WorkOrderItem(
            id = 3,
            orderNumber = "WO-2024-003",
            equipmentName = "自动焊接机 C1",
            equipmentCode = "EQ-1003",
            problemTitle = "焊接温度异常",
            problemDescription = "焊接温度控制不稳定，导致焊缝质量下降。",
            priority = Priority.MEDIUM,
            status = WorkOrderStatus.COMPLETED,
            createdAt = "2024-06-13 10:00",
            timeline = listOf(
                TimelineEvent("2024-06-13 10:00", "工单创建", "系统"),
                TimelineEvent("2024-06-13 10:30", "工单已接取", "李工"),
                TimelineEvent("2024-06-13 11:00", "开始维修", "李工"),
                TimelineEvent("2024-06-13 14:00", "维修完成", "李工"),
            ),
            solutionNotes = "更换温控传感器，重新校准温度参数。"
        ),
        WorkOrderItem(
            id = 4,
            orderNumber = "WO-2024-004",
            equipmentName = "输送带系统 D1",
            equipmentCode = "EQ-1004",
            problemTitle = "皮带跑偏",
            problemDescription = "输送带运行时偏向一侧，可能导致皮带磨损加剧。",
            priority = Priority.LOW,
            status = WorkOrderStatus.PENDING,
            createdAt = "2024-06-12 16:45",
            timeline = listOf(
                TimelineEvent("2024-06-12 16:45", "工单创建", "系统"),
            )
        ),
    )

    fun loadOrders() {
        viewModelScope.launch {
            _listState.update { it.copy(isLoading = true) }
            try {
                kotlinx.coroutines.delay(800)
                _listState.update {
                    it.copy(isLoading = false, orders = mockOrders)
                }
            } catch (e: Exception) {
                _listState.update { it.copy(isLoading = false, error = e.message) }
            }
        }
    }

    fun selectTab(tabIndex: Int) {
        _listState.update { it.copy(selectedTab = tabIndex) }
    }

    fun getFilteredOrders(): List<WorkOrderItem> {
        val state = _listState.value
        return when (state.selectedTab) {
            0 -> state.orders
            1 -> state.orders.filter { it.status == WorkOrderStatus.PENDING }
            2 -> state.orders.filter { it.status == WorkOrderStatus.IN_PROGRESS }
            3 -> state.orders.filter { it.status == WorkOrderStatus.COMPLETED }
            else -> state.orders
        }
    }

    fun loadOrderDetail(orderId: Long) {
        viewModelScope.launch {
            _detailState.update { it.copy(isLoading = true) }
            try {
                val order = mockOrders.find { it.id == orderId }
                _detailState.update { it.copy(isLoading = false, order = order) }
            } catch (e: Exception) {
                _detailState.update { it.copy(isLoading = false, error = e.message) }
            }
        }
    }

    fun acceptOrder(orderId: Long) {
        viewModelScope.launch {
            try {
                _detailState.update { state ->
                    state.copy(
                        order = state.order?.copy(
                            status = WorkOrderStatus.IN_PROGRESS,
                            timeline = state.order.timeline + TimelineEvent(
                                time = "2024-06-15 10:00",
                                description = "工单已接取",
                                operator = "当前用户"
                            )
                        ),
                        actionSuccess = true
                    )
                }
            } catch (e: Exception) {
                _detailState.update { it.copy(error = e.message) }
            }
        }
    }

    fun startWork(orderId: Long) {
        viewModelScope.launch {
            try {
                _detailState.update { state ->
                    state.copy(
                        order = state.order?.copy(
                            timeline = state.order.timeline + TimelineEvent(
                                time = "2024-06-15 10:30",
                                description = "开始维修",
                                operator = "当前用户"
                            )
                        ),
                        actionSuccess = true
                    )
                }
            } catch (e: Exception) {
                _detailState.update { it.copy(error = e.message) }
            }
        }
    }

    fun completeOrder(orderId: Long, solutionNotes: String) {
        viewModelScope.launch {
            try {
                _detailState.update { state ->
                    state.copy(
                        order = state.order?.copy(
                            status = WorkOrderStatus.COMPLETED,
                            solutionNotes = solutionNotes,
                            timeline = state.order.timeline + TimelineEvent(
                                time = "2024-06-15 11:00",
                                description = "维修完成",
                                operator = "当前用户"
                            )
                        ),
                        actionSuccess = true
                    )
                }
            } catch (e: Exception) {
                _detailState.update { it.copy(error = e.message) }
            }
        }
    }

    fun clearActionSuccess() {
        _detailState.update { it.copy(actionSuccess = false) }
    }
}
