import { createBrowserRouter, Navigate, Outlet, Link } from 'react-router-dom'
import { useAuthStore } from './stores/authStore'
import DashboardPage from './pages/dashboard/DashboardPage'
import MyTasksPage from './pages/tasks/MyTasksPage'
import TaskDetailPage from './pages/tasks/TaskDetailPage'
import PlanListPage from './pages/inspection/PlanListPage'
import PlanFormPage from './pages/inspection/PlanFormPage'
import EquipmentListPage from './pages/equipment/EquipmentListPage'
import OrderListPage from './pages/repair/OrderListPage'
import SettingsPage from './pages/settings/SettingsPage'
import AnalyticsPage from './pages/analytics/AnalyticsPage'
import NotificationPage from './pages/notifications/NotificationPage'
import LoginPage from './pages/auth/LoginPage'
import AppLayout from './components/layout/AppLayout'

const PrivateRoute = ({ children }: { children: React.ReactNode }) => {
  const isLoggedIn = useAuthStore((state) => state.isLoggedIn)
  if (!isLoggedIn) {
    return <Navigate to="/login" />
  }
  return children
}

const PublicRoute = ({ children }: { children: React.ReactNode }) => {
  const isLoggedIn = useAuthStore((state) => state.isLoggedIn)
  if (isLoggedIn) {
    return <Navigate to="/" />
  }
  return children
}

export const router = createBrowserRouter([
  {
    path: '/login',
    element: (
      <PublicRoute>
        <LoginPage />
      </PublicRoute>
    ),
  },
  {
    path: '/',
    element: (
      <PrivateRoute>
        <AppLayout />
      </PrivateRoute>
    ),
    children: [
      { index: true, element: <DashboardPage /> },
      { path: 'my-tasks', element: <MyTasksPage /> },
      { path: 'tasks/:id', element: <TaskDetailPage /> },
      { path: 'inspection/plans', element: <PlanListPage /> },
      { path: 'inspection/plans/new', element: <PlanFormPage /> },
      { path: 'equipment', element: <EquipmentListPage /> },
      { path: 'repair/orders', element: <OrderListPage /> },
      { path: 'analytics', element: <AnalyticsPage /> },
      { path: 'notifications', element: <NotificationPage /> },
      { path: 'settings', element: <SettingsPage /> },
    ],
  },
  {
    path: '*',
    element: (
      <PrivateRoute>
        <div className="min-h-screen flex flex-col items-center justify-center p-8">
          <h1 className="text-3xl font-bold text-slate-800 mb-2">404</h1>
          <p className="text-slate-500 mb-4">页面不存在</p>
          <Link to="/" className="text-blue-600 hover:underline">返回首页</Link>
        </div>
      </PrivateRoute>
    ),
  },
])