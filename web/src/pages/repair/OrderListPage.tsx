import { Button } from '@/components/ui/button'
import { Badge } from '@/components/ui/badge'
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from '@/components/ui/table'
import { Plus, Edit, Eye, Clock } from 'lucide-react'

export default function OrderListPage() {
  const orders = [
    { id: 1, orderNo: 'WO001', equipment: '空压机A', title: '空压机压力不足', priority: 'high', status: 'pending', createdAt: '2024-06-15 09:00' },
    { id: 2, orderNo: 'WO002', equipment: '冷却泵', title: '冷却泵异响', priority: 'medium', status: 'in_progress', createdAt: '2024-06-14 14:30' },
    { id: 3, orderNo: 'WO003', equipment: '配电柜', title: '接线端子松动', priority: 'urgent', status: 'assigned', createdAt: '2024-06-15 10:00' },
    { id: 4, orderNo: 'WO004', equipment: '传送带', title: '传送带跑偏', priority: 'normal', status: 'completed', createdAt: '2024-06-13 08:00' },
  ]

  const priorityConfig = {
    low: { label: '低', className: 'bg-gray-100 text-gray-800' },
    normal: { label: '普通', className: 'bg-blue-100 text-blue-800' },
    high: { label: '高', className: 'bg-yellow-100 text-yellow-800' },
    urgent: { label: '紧急', className: 'bg-red-100 text-red-800' },
  }

  const statusConfig = {
    pending: { label: '待指派', className: 'bg-gray-100 text-gray-800' },
    assigned: { label: '已指派', className: 'bg-blue-100 text-blue-800' },
    in_progress: { label: '处理中', className: 'bg-yellow-100 text-yellow-800' },
    completed: { label: '已完成', className: 'bg-green-100 text-green-800' },
  }

  return (
    <div className="flex flex-col gap-4 p-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-semibold">维修工单</h1>
          <p className="text-muted-foreground">管理维修工单和处理进度</p>
        </div>
        <Button className="gap-2">
          <Plus className="w-4 h-4" />
          新建工单
        </Button>
      </div>

      <div className="rounded-md border">
        <Table>
          <TableHeader>
            <TableRow>
              <TableHead>工单号</TableHead>
              <TableHead>设备</TableHead>
              <TableHead>问题描述</TableHead>
              <TableHead>优先级</TableHead>
              <TableHead>状态</TableHead>
              <TableHead>创建时间</TableHead>
              <TableHead>操作</TableHead>
            </TableRow>
          </TableHeader>
          <TableBody>
            {orders.map((order) => (
              <TableRow key={order.id}>
                <TableCell className="font-medium">{order.orderNo}</TableCell>
                <TableCell>{order.equipment}</TableCell>
                <TableCell>{order.title}</TableCell>
                <TableCell>
                  <Badge className={priorityConfig[order.priority as keyof typeof priorityConfig].className}>
                    {priorityConfig[order.priority as keyof typeof priorityConfig].label}
                  </Badge>
                </TableCell>
                <TableCell>
                  <Badge className={statusConfig[order.status as keyof typeof statusConfig].className}>
                    {statusConfig[order.status as keyof typeof statusConfig].label}
                  </Badge>
                </TableCell>
                <TableCell className="flex items-center gap-1">
                  <Clock className="w-3 h-3" />
                  {order.createdAt}
                </TableCell>
                <TableCell>
                  <div className="flex items-center gap-2">
                    <Button variant="ghost" size="sm">
                      <Eye className="w-3 h-3" />
                    </Button>
                    <Button variant="ghost" size="sm">
                      <Edit className="w-3 h-3" />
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