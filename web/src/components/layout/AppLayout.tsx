import { useState } from 'react'
import { Link, Outlet, useLocation } from 'react-router-dom'
import { useAuthStore } from '@/stores/authStore'
import { useNotificationStore } from '@/stores/notificationStore'
import { Button } from '@/components/ui/button'
import {
  LayoutDashboard,
  ClipboardList,
  CheckSquare,
  Cog,
  Wrench,
  BarChart3,
  Bell,
  Settings,
  LogOut,
  ChevronLeft,
  ChevronRight,
  Search,
  Menu,
  X,
  QrCode,
} from 'lucide-react'

const menuItems = [
  { path: '/', label: '工作台', icon: LayoutDashboard },
  { path: '/my-tasks', label: '我的任务', icon: CheckSquare },
  { path: '/inspection/plans', label: '点检计划', icon: ClipboardList },
  { path: '/equipment', label: '设备管理', icon: Cog },
  { path: '/repair/orders', label: '维修工单', icon: Wrench },
  { path: '/analytics', label: '数据分析', icon: BarChart3 },
  { path: '/notifications', label: '通知中心', icon: Bell },
  { path: '/settings', label: '系统设置', icon: Settings },
]

export default function AppLayout() {
  const location = useLocation()
  const [sidebarOpen, setSidebarOpen] = useState(true)
  const [mobileOpen, setMobileOpen] = useState(false)
  const user = useAuthStore((s) => s.user)
  const logout = useAuthStore((s) => s.logout)
  const unreadCount = useNotificationStore((s) => s.unreadCount)

  const getPageTitle = () => {
    const item = menuItems.find((m) => {
      if (m.path === '/') return location.pathname === '/'
      return location.pathname.startsWith(m.path)
    })
    return item?.label || '工作台'
  }

  return (
    <div className="min-h-screen bg-slate-50 flex">
      {mobileOpen && (
        <div
          className="fixed inset-0 bg-black/40 z-40 md:hidden"
          onClick={() => setMobileOpen(false)}
        />
      )}

      <aside
        className={`${sidebarOpen ? 'w-60' : 'w-16'} ${mobileOpen ? 'translate-x-0' : '-translate-x-full'} fixed md:translate-x-0 z-50 h-screen bg-white border-r border-slate-200 transition-all duration-200 flex flex-col`}
      >
        <div className="h-16 flex items-center justify-between px-4 border-b border-slate-200">
          {sidebarOpen && (
            <Link to="/" className="flex items-center gap-2">
              <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-blue-500 to-blue-700 flex items-center justify-center">
                <QrCode className="w-5 h-5 text-white" />
              </div>
              <span className="font-bold text-slate-800">EIMP</span>
            </Link>
          )}
          <button
            onClick={() => {
              if (window.innerWidth < 768) setMobileOpen(false)
              else setSidebarOpen(!sidebarOpen)
            }}
            className="p-1.5 text-slate-500 hover:bg-slate-100 rounded-md"
          >
            {mobileOpen ? <X className="w-5 h-5" /> : (sidebarOpen ? <ChevronLeft className="w-5 h-5" /> : <ChevronRight className="w-5 h-5" />)}
          </button>
        </div>

        <nav className="flex-1 py-3 px-3 space-y-1 overflow-y-auto">
          {menuItems.map((item) => {
            const Icon = item.icon
            const isActive = item.path === '/'
              ? location.pathname === '/'
              : location.pathname.startsWith(item.path)
            const showBadge = item.path === '/notifications' && unreadCount > 0
            return (
              <Link
                key={item.path}
                to={item.path}
                onClick={() => setMobileOpen(false)}
                className={`${isActive ? 'bg-blue-50 text-blue-700' : 'text-slate-600 hover:bg-slate-100'} flex items-center gap-3 px-3 py-2.5 rounded-lg transition-colors text-sm font-medium`}
              >
                <Icon className="w-5 h-5 flex-shrink-0" />
                {sidebarOpen && <span>{item.label}</span>}
                {showBadge && sidebarOpen && (
                  <span className="ml-auto bg-red-500 text-white text-xs rounded-full px-2 py-0.5 min-w-[20px] text-center">
                    {unreadCount > 99 ? '99+' : unreadCount}
                  </span>
                )}
                {showBadge && !sidebarOpen && (
                  <span className="absolute left-9 top-1.5 w-2 h-2 bg-red-500 rounded-full" />
                )}
              </Link>
            )
          })}
        </nav>

        <div className="border-t border-slate-200 p-3">
          {sidebarOpen ? (
            <div className="flex items-center gap-3">
              <div className="w-9 h-9 rounded-full bg-gradient-to-br from-blue-400 to-blue-600 flex items-center justify-center text-white font-medium text-sm">
                {user?.full_name?.[0] || user?.username?.[0] || 'U'}
              </div>
              <div className="flex-1 min-w-0">
                <div className="text-sm font-medium text-slate-800 truncate">
                  {user?.full_name || user?.username}
                </div>
                <div className="text-xs text-slate-500 truncate">{user?.role}</div>
              </div>
              <button
                onClick={logout}
                className="p-1.5 text-slate-500 hover:bg-slate-100 rounded-md"
              >
                <LogOut className="w-4 h-4" />
              </button>
            </div>
          ) : (
            <button
              onClick={logout}
              className="w-full p-1.5 text-slate-500 hover:bg-slate-100 rounded-md flex justify-center"
            >
              <LogOut className="w-5 h-5" />
            </button>
          )}
        </div>
      </aside>

      <main className={`${sidebarOpen ? 'md:ml-60' : 'md:ml-16'} flex-1 flex flex-col min-h-screen transition-all duration-200`}>
        <header className="h-16 bg-white border-b border-slate-200 flex items-center justify-between px-6 sticky top-0 z-30">
          <div className="flex items-center gap-4">
            <button
              onClick={() => setMobileOpen(true)}
              className="md:hidden p-1.5 text-slate-500 hover:bg-slate-100 rounded-md"
            >
              <Menu className="w-5 h-5" />
            </button>
            <div>
              <h1 className="text-lg font-semibold text-slate-800">{getPageTitle()}</h1>
            </div>
          </div>

          <div className="flex items-center gap-3">
            <div className="relative hidden md:block">
              <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-slate-400" />
              <input
                type="text"
                placeholder="搜索..."
                className="w-60 h-9 pl-10 pr-3 border border-slate-200 rounded-md text-sm bg-slate-50 focus:bg-white focus:border-blue-400 outline-none transition-colors"
              />
            </div>

            <Link
              to="/notifications"
              className="relative p-2 text-slate-500 hover:bg-slate-100 rounded-md"
            >
              <Bell className="w-5 h-5" />
              {unreadCount > 0 && (
                <span className="absolute top-1 right-1 w-4 h-4 bg-red-500 text-white text-xs rounded-full flex items-center justify-center">
                  {unreadCount > 9 ? '9+' : unreadCount}
                </span>
              )}
            </Link>

            <Button variant="outline" size="sm">
              导出报表
            </Button>
          </div>
        </header>

        <div className="flex-1 overflow-y-auto">
          <Outlet />
        </div>
      </main>
    </div>
  )
}
