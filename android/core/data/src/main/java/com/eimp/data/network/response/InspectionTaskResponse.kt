package com.eimp.data.network.response

import kotlinx.serialization.Serializable

@Serializable
data class InspectionTaskResponse(
    val id: Long,
    val plan_id: Long,
    val equipment_id: Long,
    val equipment_code: String,
    val equipment_name: String,
    val status: String,
    val scheduled_time: String,
    val created_at: String,
)