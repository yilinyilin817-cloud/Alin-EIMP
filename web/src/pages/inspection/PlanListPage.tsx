import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Badge } from '@/components/ui/badge'
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from '@/components/ui/table'
import { Search, Plus, Edit, Trash2, Calendar } from 'lucide-react'

export default function PlanListPage() {
  const plans = [
    { id: 1, name: '空压机日常点检', type: 'daily', equipmentCount: 5, status: 'active', creator: '张三', createdAt: '2024-06-01' },
    { id: 2, name: '冷却系统周检', type: 'weekly', equipmentCount: 3, status: 'active', creator: '李四', createdAt: '2024-06-01' },
    { id: 3, name: '配电系统月检', type: 'monthly', equipmentCount: 8, status: 'paused', creator: '王五', createdAt: '2024-06-01' },
    { id: 4, name: '新设备调试检', type: 'custom', equipmentCount: 2, status: 'draft', creator: '赵六', createdAt: '2024-06-15' },
  ]

  const typeConfig = {
    daily: { label: '每日', className: 'bg-green-100 text-green-800' },
    weekly: { label: '每周', className: 'bg-blue-100 text-blue-800' },
    monthly: { label: '每月', className: 'bg-purple-100 text-purple-800' },
    custom: { label: '自定义', className: 'bg-gray-100 text-gray-800' },
  }

  const statusConfig = {
    active: { label: '进行中', className: 'bg-green-100 text-green-800' },
    paused: { label: '已暂停', className: 'bg-yellow-100 text-yellow-800' },
    draft: { label: '草稿', className: 'bg-gray-100 text-gray-800' },
    completed: { label: '已完成', className: 'bg-blue-100 text-blue-800' },
  }

  return (
    <div className="flex flex-col gap-4 p-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-semibold">点检计划</h1>
          <p className="text-muted-foreground">管理点检计划和任务</p>
        </div>
        <Button className="gap-2">
          <Plus className="w-4 h-4" />
          新建计划
        </Button>
      </div>

      <div className="flex items-center gap-4">
        <div className="relative flex-1 max-w-md">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-muted-foreground" />
          <Input placeholder="搜索计划名称..." className="pl-10" />
        </div>
        <select className="h-10 px-3 rounded-md border border-input bg-background">
          <option value="all">全部类型</option>
          <option value="daily">每日点检</option>
          <option value="weekly">每周点检</option>
          <option value="monthly">每月点检</option>
        </select>
        <select className="h-10 px-3 rounded-md border border-input bg-background">
          <option value="all">全部状态</option>
          <option value="active">进行中</option>
          <option value="paused">已暂停</option>
          <option value="draft">草稿</option>
        </select>
      </div>

      <div className="rounded-md border">
        <Table>
          <TableHeader>
            <TableRow>
              <TableHead>计划名称</TableHead>
              <TableHead>计划类型</TableHead>
              <TableHead>设备数量</TableHead>
              <TableHead>状态</TableHead>
              <TableHead>创建人</TableHead>
              <TableHead>创建时间</TableHead>
              <TableHead>操作</TableHead>
            </TableRow>
          </TableHeader>
          <TableBody>
            {plans.map((plan) => (
              <TableRow key={plan.id}>
                <TableCell className="font-medium">{plan.name}</TableCell>
                <TableCell>
                  <Badge className={typeConfig[plan.type as keyof typeof typeConfig].className}>
                    {typeConfig[plan.type as keyof typeof typeConfig].label}
                  </Badge>
                </TableCell>
                <TableCell>{plan.equipmentCount} 台</TableCell>
                <TableCell>
                  <Badge className={statusConfig[plan.status as keyof typeof statusConfig].className}>
                    {statusConfig[plan.status as keyof typeof statusConfig].label}
                  </Badge>
                </TableCell>
                <TableCell>{plan.creator}</TableCell>
                <TableCell className="flex items-center gap-1">
                  <Calendar className="w-3 h-3" />
                  {plan.createdAt}
                </TableCell>
                <TableCell>
                  <div className="flex items-center gap-2">
                    <Button variant="ghost" size="sm">
                      <Edit className="w-3 h-3" />
                    </Button>
                    <Button variant="ghost" size="sm" className="text-red-500">
                      <Trash2 className="w-3 h-3" />
                    </Button>
                  </div>
                </TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </div>
    </div>
  )
}