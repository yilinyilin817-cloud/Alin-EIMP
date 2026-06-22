import { useState } from 'react'
import { Link } from 'react-router-dom'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from '@/components/ui/table'
import { Calendar, Eye } from 'lucide-react'

const tabs = [
  { key: 'all', label: '全部' },
  { key: 'pending', label: '待点检' },
  { key: 'completed', label: '已完成' },
  { key: 'overdue', label: '已逾期' },
]

const tasks = [
  { id: 1, code: 'EQ-001', name: '空压机A', type: 'daily', scheduled: '2024-06-15 09:00', assignee: '张三', status: 'pending' },
  { id: 2, code: 'EQ-002', name: '空压机B', type: 'daily', scheduled: '2024-06-15 10:00', assignee: '李四', status: 'completed' },
  { id: 3, code: 'EQ-003', name: '冷却泵', type: 'weekly', scheduled: '2024-06-14 14:00', assignee: '王五', status: 'overdue' },
  { id: 4, code: 'EQ-004', name: '配电柜', type: 'monthly', scheduled: '2024-06-15 11:00', assignee: '赵六', status: 'pending' },
  { id: 5, code: 'EQ-005', name: '传送带', type: 'daily', scheduled: '2024-06-15 13:00', assignee: '张三', status: 'in_progress' },
  { id: 6, code: 'EQ-006', name: '电机组', type: 'weekly', scheduled: '2024-06-13 15:00', assignee: '李四', status: 'completed' },
]

const statusConfig: Record<string, { label: string; className: string }> = {
  pending: { label: '待点检', className: 'bg-blue-100 text-blue-800' },
  in_progress: { label: '进行中', className: 'bg-yellow-100 text-yellow-800' },
  completed: { label: '已完成', className: 'bg-green-100 text-green-800' },
  overdue: { label: '已逾期', className: 'bg-red-100 text-red-800' },
}

const typeConfig: Record<string, string> = {
  daily: '每日',
  weekly: '每周',
  monthly: '每月',
  custom: '自定义',
}

export default function MyTasksPage() {
  const [activeTab, setActiveTab] = useState('all')
  const [search, setSearch] = useState('')

  const filtered = tasks.filter((t) => {
    if (activeTab !== 'all' && t.status !== activeTab) return false
    if (search && !(t.code.includes(search) || t.name.includes(search))) return false
    return true
  })

  return (
    <div className="flex flex-col gap-4 p-6">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <h1 className="text-2xl font-semibold text-slate-800">我的任务</h1>
          <p className="text-sm text-slate-500">当前分配给您的点检任务</p>
        </div>
      </div>

      <Card>
        <CardContent className="p-0">
          <div className="flex flex-wrap items-center gap-2 border-b border-slate-200 px-6 py-3">
            {tabs.map((tab) => (
              <button
                key={tab.key}
                onClick={() => setActiveTab(tab.key)}
                className={`px-4 py-2 rounded-md text-sm font-medium transition-colors ${activeTab === tab.key ? 'bg-blue-600 text-white' : 'text-slate-600 hover:bg-slate-100'}`}
              >
                {tab.label}
                <span className="ml-1 text-xs opacity-70">
                  ({tab.key === 'all' ? tasks.length : tasks.filter((t) => t.status === tab.key).length})
                </span>
              </button>
            ))}

            <div className="ml-auto">
              <Input
                placeholder="搜索设备..."
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                prefix={<span className="text-slate-400">🔍</span>}
              />
            </div>
          </div>

          <div className="overflow-x-auto">
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>设备编号</TableHead>
                  <TableHead>设备名称</TableHead>
                  <TableHead>类型</TableHead>
                  <TableHead>计划时间</TableHead>
                  <TableHead>状态</TableHead>
                  <TableHead>操作</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {filtered.length === 0 ? (
                  <TableRow>
                    <TableCell colSpan={6} className="h-24 text-center text-slate-400">
                      暂无任务数据
                    </TableCell>
                  </TableRow>
                ) : (
                  filtered.map((task) => (
                    <TableRow key={task.id}>
                      <TableCell className="font-medium">{task.code}</TableCell>
                      <TableCell>{task.name}</TableCell>
                      <TableCell>
                        <Badge variant="outline">{typeConfig[task.type]}</Badge>
                      </TableCell>
                      <TableCell className="flex items-center gap-1 text-sm text-slate-500">
                        <Calendar className="w-3.5 h-3.5" />
                        {task.scheduled}
                      </TableCell>
                      <TableCell>
                        <Badge className={statusConfig[task.status].className}>
                          {statusConfig[task.status].label}
                        </Badge>
                      </TableCell>
                      <TableCell>
                        <Link to={`/tasks/${task.id}`}>
                          <Button variant="ghost" size="sm" className="gap-1">
                            <Eye className="w-3.5 h-3.5" />
                            查看
                          </Button>
                        </Link>
                      </TableCell>
                    </TableRow>
                  ))
                )}
              </TableBody>
            </Table>
          </div>
        </CardContent>
      </Card>
    </div>
  )
}
