package com.eimp.data.network

import com.eimp.data.network.response.UserResponse
import kotlinx.serialization.Serializable

@Serializable
data class NetworkResponse<T>(
    val code: Int,
    val message: String,
    val data: T?,
)

@Serializable
data class UserResponse(
    val id: Long,
    val username: String,
    val full_name: String,
    val role: String,
)