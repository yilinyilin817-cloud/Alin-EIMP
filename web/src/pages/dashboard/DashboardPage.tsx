import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import { Button } from '@/components/ui/button'
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from '@/components/ui/table'
import {
  ClipboardList,
  CheckCircle,
  AlertTriangle,
  Cog,
  BarChart3,
} from 'lucide-react'

export default function DashboardPage() {
  const todayTasks = [
    { id: 1, code: 'EQ-001', name: '空压机A', scheduled: '09:00', assignee: '张三', status: 'completed' },
    { id: 2, code: 'EQ-002', name: '空压机B', scheduled: '10:00', assignee: '李四', status: 'pending' },
    { id: 3, code: 'EQ-003', name: '冷却泵', scheduled: '11:00', assignee: '王五', status: 'overdue' },
  ]

  const statusConfig = {
    completed: { label: '已完成', className: 'bg-green-100 text-green-800' },
    pending: { label: '待点检', className: 'bg-blue-100 text-blue-800' },
    overdue: { label: '已逾期', className: 'bg-red-100 text-red-800' },
  }

  return (
    <div className="flex flex-col gap-6 p-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-semibold tracking-tight">工作台</h1>
          <p className="text-muted-foreground">设备点检管理平台</p>
        </div>
        <div className="flex gap-2">
          <Button variant="outline">导出报表</Button>
          <Button>新建计划</Button>
        </div>
      </div>

      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">今日待检任务</CardTitle>
            <ClipboardList className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">24</div>
            <p className="text-xs text-muted-foreground">较昨日 +3</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">本周完成率</CardTitle>
            <CheckCircle className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">87.5%</div>
            <p className="text-xs text-muted-foreground">较上周 +5.2%</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">待处理异常</CardTitle>
            <AlertTriangle className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">8</div>
            <Badge variant="destructive">3项紧急</Badge>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">设备完好率</CardTitle>
            <Cog className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">96.2%</div>
            <p className="text-xs text-muted-foreground">目标: 95%</p>
          </CardContent>
        </Card>
      </div>

      <Card>
        <CardHeader className="flex flex-row items-center justify-between">
          <div>
            <CardTitle>待处理任务</CardTitle>
            <CardDescription>今日尚未完成</CardDescription>
          </div>
          <Button variant="ghost" size="sm">查看全部 →</Button>
        </CardHeader>
        <CardContent>
          <Table>
            <TableHeader>
              <TableRow>
                <TableHead>设备编号</TableHead>
                <TableHead>设备名称</TableHead>
                <TableHead>计划时间</TableHead>
                <TableHead>负责人</TableHead>
                <TableHead>状态</TableHead>
                <TableHead>操作</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {todayTasks.map((task) => (
                <TableRow key={task.id}>
                  <TableCell className="font-medium">{task.code}</TableCell>
                  <TableCell>{task.name}</TableCell>
                  <TableCell>{task.scheduled}</TableCell>
                  <TableCell>{task.assignee}</TableCell>
                  <TableCell>
                    <Badge className={statusConfig[task.status as keyof typeof statusConfig].className}>
                      {statusConfig[task.status as keyof typeof statusConfig].label}
                    </Badge>
                  </TableCell>
                  <TableCell>
                    <Button variant="ghost" size="sm">查看</Button>
                  </TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </CardContent>
      </Card>
    </div>
  )
}