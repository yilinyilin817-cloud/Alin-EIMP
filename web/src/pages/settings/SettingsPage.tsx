import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { User, Lock, Bell, Palette } from 'lucide-react'
import { useAuthStore } from '@/stores/authStore'

export default function SettingsPage() {
  const user = useAuthStore((state) => state.user)
  const logout = useAuthStore((state) => state.logout)

  return (
    <div className="flex flex-col gap-6 p-6">
      <h1 className="text-2xl font-semibold">系统设置</h1>

      <div className="grid gap-6 md:grid-cols-2">
        <Card>
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <User className="w-4 h-4" />
              个人信息
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="space-y-2">
              <Label>用户名</Label>
              <Input value={user?.username || ''} disabled className="bg-muted" />
            </div>
            <div className="space-y-2">
              <Label>姓名</Label>
              <Input value={user?.full_name || ''} disabled className="bg-muted" />
            </div>
            <div className="space-y-2">
              <Label>角色</Label>
              <Input value={user?.role || ''} disabled className="bg-muted" />
            </div>
            <Button variant="outline">编辑资料</Button>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <Lock className="w-4 h-4" />
              安全设置
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <Button variant="outline" className="w-full justify-start">
              修改密码
            </Button>
            <Button variant="outline" className="w-full justify-start">
              绑定手机号
            </Button>
            <Button variant="outline" className="w-full justify-start">
              绑定邮箱
            </Button>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <Bell className="w-4 h-4" />
              通知设置
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="flex items-center justify-between">
              <span>任务提醒</span>
              <div className="w-12 h-6 rounded-full bg-primary" />
            </div>
            <div className="flex items-center justify-between">
              <span>异常通知</span>
              <div className="w-12 h-6 rounded-full bg-primary" />
            </div>
            <div className="flex items-center justify-between">
              <span>工单更新</span>
              <div className="w-12 h-6 rounded-full bg-muted" />
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              <Palette className="w-4 h-4" />
              外观设置
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <select className="w-full h-10 px-3 rounded-md border border-input bg-background">
              <option value="auto">跟随系统</option>
              <option value="light">亮色模式</option>
              <option value="dark">暗色模式</option>
            </select>
            <select className="w-full h-10 px-3 rounded-md border border-input bg-background">
              <option value="zh">简体中文</option>
              <option value="en">English</option>
            </select>
          </CardContent>
        </Card>
      </div>

      <Card>
        <CardContent>
          <Button variant="destructive" onClick={logout}>
            退出登录
          </Button>
        </CardContent>
      </Card>
    </div>
  )
}