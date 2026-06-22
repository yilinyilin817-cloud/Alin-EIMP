import {
  ClipboardList,
  Cog,
  Dashboard,
  FileSearch,
  Settings,
  Wrench,
} from 'lucide-react'

export interface MenuItem {
  id: string
  label: string
  icon: typeof Dashboard
  path: string
  badge?: number
}

export const menuItems: MenuItem[] = [
  { id: 'dashboard', label: '工作台', icon: Dashboard, path: '/' },
  { id: 'inspection', label: '点检管理', icon: ClipboardList, path: '/inspection/plans' },
  { id: 'equipment', label: '设备管理', icon: FileSearch, path: '/equipment' },
  { id: 'repair', label: '维修工单', icon: Wrench, path: '/repair/orders' },
  { id: 'settings', label: '系统设置', icon: Settings, path: '/settings' },
]