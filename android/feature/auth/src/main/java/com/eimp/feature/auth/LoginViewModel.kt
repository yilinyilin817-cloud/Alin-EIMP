package com.eimp.feature.auth

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.eimp.data.network.EIMPApi
import dagger.hilt.android.lifecycle.ViewModelInject
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.launch

class LoginViewModel @ViewModelInject constructor(
    private val api: EIMPApi,
) : ViewModel() {

    private val _isLoading = MutableStateFlow(false)
    val isLoading = _isLoading.asStateFlow()

    private val _error = MutableStateFlow<String?>(null)
    val error = _error.asStateFlow()

    fun login(username: String, password: String) {
        viewModelScope.launch {
            _isLoading.value = true
            _error.value = null
            try {
                val response = api.login(username, password)
                if (response.code == 200) {
                    response.data?.let {
                    }
                } else {
                    _error.value = response.message
                }
            } catch (e: Exception) {
                _error.value = "登录失败"
            } finally {
                _isLoading.value = false
            }
        }
    }
}