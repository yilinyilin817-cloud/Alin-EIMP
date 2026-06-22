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
import { Search, Plus, Edit, Trash2, QrCode } from 'lucide-react'

export default function EquipmentListPage() {
  const equipments = [
    { id: 1, code: 'EQ-001', name: '空压机A', category: '空压机', location: '车间A-01', status: 'normal', importance: 'A' },
    { id: 2, code: 'EQ-002', name: '空压机B', category: '空压机', location: '车间A-02', status: 'normal', importance: 'A' },
    { id: 3, code: 'EQ-003', name: '冷却泵', category: '泵', location: '车间B-01', status: 'maintenance', importance: 'B' },
    { id: 4, code: 'EQ-004', name: '配电柜', category: '电气设备', location: '配电室', status: 'normal', importance: 'A' },
    { id: 5, code: 'EQ-005', name: '传送带', category: '输送设备', location: '车间C', status: 'fault', importance: 'C' },
  ]

  const statusConfig = {
    normal: { label: '正常', className: 'bg-green-100 text-green-800' },
    idle: { label: '闲置', className: 'bg-gray-100 text-gray-800' },
    maintenance: { label: '维护中', className: 'bg-yellow-100 text-yellow-800' },
    fault: { label: '故障', className: 'bg-red-100 text-red-800' },
    scrapped: { label: '已报废', className: 'bg-gray-100 text-gray-800' },
  }

  const importanceConfig = {
    A: { label: 'A', className: 'bg-red-100 text-red-800' },
    B: { label: 'B', className: 'bg-yellow-100 text-yellow-800' },
    C: { label: 'C', className: 'bg-blue-100 text-blue-800' },
    D: { label: 'D', className: 'bg-gray-100 text-gray-800' },
  }

  return (
    <div className="flex flex-col gap-4 p-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-semibold">设备管理</h1>
          <p className="text-muted-foreground">管理设备信息和二维码</p>
        </div>
        <Button className="gap-2">
          <Plus className="w-4 h-4" />
          新建设备
        </Button>
      </div>

      <div className="flex items-center gap-4">
        <div className="relative flex-1 max-w-md">
          <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-muted-foreground" />
          <Input placeholder="搜索设备编号或名称..." className="pl-10" />
        </div>
        <select className="h-10 px-3 rounded-md border border-input bg-background">
          <option value="all">全部状态</option>
          <option value="normal">正常</option>
          <option value="maintenance">维护中</option>
          <option value="fault">故障</option>
        </select>
      </div>

      <div className="rounded-md border">
        <Table>
          <TableHeader>
            <TableRow>
              <TableHead>设备编号</TableHead>
              <TableHead>设备名称</TableHead>
              <TableHead>分类</TableHead>
              <TableHead>位置</TableHead>
              <TableHead>重要等级</TableHead>
              <TableHead>状态</TableHead>
              <TableHead>操作</TableHead>
            </TableRow>
          </TableHeader>
          <TableBody>
            {equipments.map((equipment) => (
              <TableRow key={equipment.id}>
                <TableCell className="font-medium">{equipment.code}</TableCell>
                <TableCell>{equipment.name}</TableCell>
                <TableCell>{equipment.category}</TableCell>
                <TableCell>{equipment.location}</TableCell>
                <TableCell>
                  <Badge className={importanceConfig[equipment.importance as keyof typeof importanceConfig].className}>
                    {equipment.importance}级
                  </Badge>
                </TableCell>
                <TableCell>
                  <Badge className={statusConfig[equipment.status as keyof typeof statusConfig].className}>
                    {statusConfig[equipment.status as keyof typeof statusConfig].label}
                  </Badge>
                </TableCell>
                <TableCell>
                  <div className="flex items-center gap-2">
                    <Button variant="ghost" size="sm">
                      <QrCode className="w-3 h-3" />
                    </Button>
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