import { useState } from 'react'
import { Card, CardContent } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import { Button } from '@/components/ui/button'
import {
  ClipboardList,
  AlertTriangle,
  Wrench,
  Bell,
  CheckCircle2,
} from 'lucide-react'

type NotificationType = 'task' | 'abnormal' | 'repair' | 'system'

interface Notification {
  id: number
  type: NotificationType
  level: 'info' | 'warning' | 'urgent'
  title: string
  content: string
  time: string
  isRead: boolean
}

const notifications: Notification[] = [
  { id: 1, type: 'task', level: 'info', title: '新的点检任务已分配', content: '您有 5 个新任务，请及时查看并完成。', time: '5 分钟前', isRead: false },
  { id: 2, type: 'abnormal', level: 'urgent', title: '异常报告需要处理', content: '设备 EQ-005 发现异常，请立即前往查看。', time: '20 分钟前', isRead: false },
  { id: 3, type: 'repair', level: 'warning', title: '维修工单已创建', content: '工单 WO-002 等待您的处理。', time: '1 小时前', isRead: false },
  { id: 4, type: 'task', level: 'info', title: '任务即将到期', content: '冷却泵周检任务将在 2 小时后到期。', time: '2 小时前', isRead: true },
  { id: 5, type: 'system', level: 'info', title: '系统升级完成', content: '平台已升级至 v1.0.2，体验新功能。', time: '昨天', isRead: true },
  { id: 6, type: 'abnormal', level: 'warning', title: '异常报告已解决', content: '空压机A异常报告已关闭。', time: '昨天', isRead: true },
  { id: 7, type: 'repair', level: 'info', title: '维修工单已完成', content: '工单 WO-001 已完成处理。', time: '2 天前', isRead: true },
  { id: 8, type: 'system', level: 'info', title: '账号安全提醒', content: '请定期修改密码以确保账号安全。', time: '3 天前', isRead: true },
]

const typeConfig: Record<NotificationType, { icon: any; color: string }> = {
  task: { icon: ClipboardList, color: 'text-blue-600 bg-blue-100' },
  abnormal: { icon: AlertTriangle, color: 'text-red-600 bg-red-100' },
  repair: { icon: Wrench, color: 'text-yellow-600 bg-yellow-100' },
  system: { icon: Bell, color: 'text-slate-600 bg-slate-100' },
}

const levelConfig: Record<string, { label: string; className: string }> = {
  info: { label: '一般', className: 'bg-blue-100 text-blue-800' },
  warning: { label: '重要', className: 'bg-yellow-100 text-yellow-800' },
  urgent: { label: '紧急', className: 'bg-red-100 text-red-800' },
}

const tabs = [
  { key: 'all', label: '全部' },
  { key: 'unread', label: '未读' },
  { key: 'read', label: '已读' },
  { key: 'task', label: '任务' },
  { key: 'abnormal', label: '异常' },
  { key: 'repair', label: '维修' },
  { key: 'system', label: '系统' },
]

export default function NotificationPage() {
  const [activeTab, setActiveTab] = useState('all')
  const [expanded, setExpanded] = useState<number | null>(null)
  const [notifList, setNotifList] = useState<Notification[]>(notifications)

  const filtered = notifList.filter((n) => {
    if (activeTab === 'unread') return !n.isRead
    if (activeTab === 'read') return n.isRead
    if (['task', 'abnormal', 'repair', 'system'].includes(activeTab)) return n.type === activeTab
    return true
  })

  const unreadCount = notifList.filter((n) => !n.isRead).length

  const markRead = (id: number) => {
    setNotifList((prev) => prev.map((n) => (n.id === id ? { ...n, isRead: true } : n)))
  }

  const markAllRead = () => {
    setNotifList((prev) => prev.map((n) => ({ ...n, isRead: true })))
  }

  return (
    <div className="flex flex-col gap-4 p-6 max-w-4xl mx-auto">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-semibold text-slate-800">通知中心</h1>
          <p className="text-sm text-slate-500 mt-0.5">
            {unreadCount > 0 ? `您有 ${unreadCount} 条未读消息` : '所有消息已阅读'}
          </p>
        </div>
        <Button variant="outline" onClick={markAllRead} disabled={unreadCount === 0} className="gap-2">
          <CheckCircle2 className="w-4 h-4" />
          标记全部已读
        </Button>
      </div>

      <div className="flex items-center gap-1 overflow-x-auto py-1">
        {tabs.map((tab) => {
          const count = tab.key === 'all' ? notifList.length :
            tab.key === 'unread' ? unreadCount :
            tab.key === 'read' ? notifList.length - unreadCount :
            notifList.filter((n) => n.type === tab.key).length
          return (
            <button
              key={tab.key}
              onClick={() => setActiveTab(tab.key)}
              className={`whitespace-nowrap px-3.5 py-1.5 rounded-full text-sm font-medium transition-colors ${activeTab === tab.key ? 'bg-blue-600 text-white' : 'text-slate-600 hover:bg-slate-100'}`}
            >
              {tab.label} {count > 0 && <span className="ml-1">({count})</span>}
            </button>
          )
        })}
      </div>

      <div className="space-y-2">
        {filtered.length === 0 ? (
          <Card>
            <CardContent className="py-12 text-center">
              <Bell className="w-12 h-12 text-slate-300 mx-auto mb-3" />
              <p className="text-slate-500">暂无通知</p>
            </CardContent>
          </Card>
        ) : (
          filtered.map((notif) => {
            const config = typeConfig[notif.type]
            const Icon = config.icon
            return (
              <Card
                key={notif.id}
                onClick={() => {
                  markRead(notif.id)
                  setExpanded(expanded === notif.id ? null : notif.id)
                }}
                className={`cursor-pointer transition-all ${!notif.isRead ? 'border-blue-200 bg-blue-50/40' : ''} hover:shadow-md`}
              >
                <CardContent className="p-4">
                  <div className="flex items-start gap-3">
                    <div className={`${config.color} p-2.5 rounded-lg flex-shrink-0`}>
                      <Icon className="w-5 h-5" />
                    </div>

                    <div className="flex-1 min-w-0">
                      <div className="flex items-start justify-between gap-2">
                        <div className="flex items-center gap-2 flex-wrap">
                          <span className="font-medium text-slate-800">{notif.title}</span>
                          <Badge className={levelConfig[notif.level].className}>
                            {levelConfig[notif.level].label}
                          </Badge>
                          {!notif.isRead && (
                            <span className="w-2 h-2 bg-blue-500 rounded-full flex-shrink-0" />
                          )}
                        </div>
                        <span className="text-xs text-slate-400 flex-shrink-0">{notif.time}</span>
                      </div>
                      <p className="text-sm text-slate-500 mt-1">{notif.content}</p>
                      {expanded === notif.id && (
                        <div className="mt-3 pt-3 border-t border-slate-200 flex gap-2">
                          <Button variant="ghost" size="sm">查看详情</Button>
                          <Button variant="ghost" size="sm">标记已读</Button>
                        </div>
                      )}
                    </div>
                  </div>
                </CardContent>
              </Card>
            )
          })
        )}
      </div>
    </div>
  )
}
