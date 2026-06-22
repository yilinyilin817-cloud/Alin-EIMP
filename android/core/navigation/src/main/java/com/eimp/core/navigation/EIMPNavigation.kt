package com.eimp.core.navigation

import androidx.compose.foundation.layout.*
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.navigation.NavDestination.Companion.hierarchy
import androidx.navigation.NavGraph.Companion.findStartDestination
import androidx.navigation.NavHostController
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.compose.currentBackStackEntryAsState
import androidx.navigation.compose.rememberNavController
import com.eimp.core.designsystem.theme.EIMPTheme
import com.eimp.core.designsystem.component.EIMPButton
import com.eimp.feature.auth.LoginScreen
import com.eimp.feature.inspection.InspectionScreen
import com.eimp.feature.inspection.InspectionFormScreen
import com.eimp.feature.scanner.QrScannerScreen
import com.eimp.feature.report.AbnormalityReportScreen
import com.eimp.feature.workorder.WorkOrderListScreen
import com.eimp.feature.workorder.WorkOrderDetailScreen

sealed class Screen(val route: String) {
    data object Login : Screen("login")
    data object Home : Screen("home")
    data object Scanner : Screen("scanner")
    data object InspectionForm : Screen("inspection-form/{taskId}")
    data object Report : Screen("report/{equipmentId}")
    data object WorkOrders : Screen("workorders")
    data object WorkOrderDetail : Screen("workorder/{id}")
    data object Profile : Screen("profile")
}

private val bottomNavItems = listOf(
    Screen.Home,
    Screen.Scanner,
    Screen.WorkOrders,
    Screen.Profile,
)

private val navLabels: Map<String, String> = mapOf(
    Screen.Home.route to "任务",
    Screen.Scanner.route to "扫码",
    Screen.WorkOrders.route to "工单",
    Screen.Profile.route to "我的",
)

private val navIcons: Map<String, ImageVector> = mapOf(
    Screen.Home.route to Icons.Default.Assignment,
    Screen.Scanner.route to Icons.Default.QrCodeScanner,
    Screen.WorkOrders.route to Icons.Default.Build,
    Screen.Profile.route to Icons.Default.Person,
)

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun EIMPNavigation(
    navController: NavHostController = rememberNavController(),
) {
    EIMPTheme {
        Scaffold(
            bottomBar = {
                val navBackStackEntry by navController.currentBackStackEntryAsState()
                val currentDestination = navBackStackEntry?.destination
                val shouldShowBottom = currentDestination?.route in listOf(
                    Screen.Home.route,
                    Screen.Scanner.route,
                    Screen.WorkOrders.route,
                    Screen.Profile.route,
                )
                if (shouldShowBottom) {
                    NavigationBar {
                        bottomNavItems.forEach { screen ->
                            NavigationBarItem(
                                selected = currentDestination?.hierarchy?.any { it.route == screen.route } == true,
                                onClick = {
                                    navController.navigate(screen.route) {
                                        popUpTo(navController.graph.findStartDestination().id) { saveState = true }
                                        launchSingleTop = true
                                        restoreState = true
                                    }
                                },
                                icon = {
                                    Icon(
                                        imageVector = navIcons[screen.route] ?: Icons.Default.Home,
                                        contentDescription = navLabels[screen.route],
                                    )
                                },
                                label = { Text(navLabels[screen.route] ?: "") },
                            )
                        }
                    }
                }
            }
        ) { innerPadding ->
            NavHost(
                navController = navController,
                startDestination = Screen.Login.route,
                modifier = Modifier.padding(innerPadding),
            ) {
                composable(Screen.Login.route) {
                    LoginScreen(onLoginSuccess = {
                        navController.navigate(Screen.Home.route) {
                            popUpTo(0) { inclusive = true }
                        }
                    })
                }

                composable(Screen.Home.route) {
                    InspectionScreen(
                        onStartInspection = { taskId ->
                            navController.navigate("inspection-form/$taskId")
                        },
                        onScanClick = {
                            navController.navigate(Screen.Scanner.route)
                        },
                    )
                }

                composable(Screen.Scanner.route) {
                    QrScannerScreen(
                        onCodeScanned = { code ->
                            navController.navigate("report/$code") {
                                popUpTo(Screen.Home.route) { saveState = true }
                            }
                        },
                        onBack = { navController.popBackStack() },
                    )
                }

                composable(Screen.InspectionForm.route) {
                    InspectionFormScreen(
                        onComplete = {
                            navController.popBackStack(Screen.Home.route, false)
                        },
                        onBack = { navController.popBackStack() },
                    )
                }

                composable(Screen.Report.route) {
                    AbnormalityReportScreen(
                        onSubmit = {
                            navController.popBackStack(Screen.Home.route, false)
                        },
                        onBack = { navController.popBackStack() },
                    )
                }

                composable(Screen.WorkOrders.route) {
                    WorkOrderListScreen(
                        onViewDetail = { id ->
                            navController.navigate("workorder/$id")
                        },
                    )
                }

                composable(Screen.WorkOrderDetail.route) {
                    WorkOrderDetailScreen(
                        onBack = { navController.popBackStack() },
                    )
                }

                composable(Screen.Profile.route) {
                    ProfileScreen(onLogout = {
                        navController.navigate(Screen.Login.route) {
                            popUpTo(0) { inclusive = true }
                        }
                    })
                }
            }
        }
    }
}

@Composable
fun ProfileScreen(onLogout: () -> Unit) {
    Column(
        modifier = Modifier
            .fillMaxSize()
            .padding(24.dp),
        verticalArrangement = Arrangement.spacedBy(16.dp),
    ) {
        Spacer(Modifier.height(24.dp))
        Card(
            modifier = Modifier.fillMaxWidth(),
        ) {
            Column(modifier = Modifier.padding(16.dp)) {
                Text(
                    text = "张工",
                    style = MaterialTheme.typography.headlineSmall,
                )
                Spacer(Modifier.height(4.dp))
                Text(
                    text = "设备点检员",
                    style = MaterialTheme.typography.bodyMedium,
                    color = MaterialTheme.colorScheme.onSurfaceVariant,
                )
            }
        }
        EIMPButton(
            onClick = onLogout,
            modifier = Modifier.fillMaxWidth(),
        ) {
            Text("退出登录")
        }
    }
}

import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.Card
import androidx.compose.material3.Text
import androidx.compose.ui.Alignment
