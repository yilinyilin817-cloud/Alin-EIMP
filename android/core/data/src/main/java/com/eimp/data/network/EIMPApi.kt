package com.eimp.data.network

import com.eimp.data.network.response.InspectionTaskResponse
import com.eimp.data.network.response.UserResponse
import retrofit2.http.GET
import retrofit2.http.Header
import retrofit2.http.POST
import retrofit2.http.Query

interface EIMPApi {
    @POST("auth/login")
    suspend fun login(
        @Query("username") username: String,
        @Query("password") password: String,
    ): NetworkResponse<TokenResponse>

    @GET("auth/me")
    suspend fun getCurrentUser(
        @Header("Authorization") token: String,
    ): NetworkResponse<UserResponse>

    @GET("inspection/tasks")
    suspend fun getTasks(
        @Header("Authorization") token: String,
        @Query("status") status: String? = null,
    ): NetworkResponse<List<InspectionTaskResponse>>

    @POST("inspection/tasks/{taskId}/complete")
    suspend fun completeTask(
        @Header("Authorization") token: String,
        @Query("taskId") taskId: Long,
    ): NetworkResponse<Void>
}

data class TokenResponse(
    val access_token: String,
    val refresh_token: String,
)