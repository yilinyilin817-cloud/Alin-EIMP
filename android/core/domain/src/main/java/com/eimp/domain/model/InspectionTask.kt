package com.eimp.domain.model

data class User(
    val id: Long,
    val username: String,
    val fullName: String,
    val role: String,
)

data class InspectionTask(
    val id: Long,
    val planId: Long,
    val equipmentId: Long,
    val equipmentCode: String,
    val equipmentName: String,
    val status: String,
    val scheduledTime: String,
    val createdAt: String,
)