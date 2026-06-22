import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import {
  ClipboardList,
  CheckCircle,
  AlertTriangle,
  Cog,
} from 'lucide-react'

const trendData = [
  { date: '周一', completed: 18, overdue: 2 },
  { date: '周二', completed: 22, overdue: 1 },
  { date: '周三', completed: 19, overdue: 3 },
  { date: '周四', completed: 25, overdue: 0 },
  { date: '周五', completed: 20, overdue: 2 },
  { date: '周六', completed: 12, overdue: 1 },
  { date: '周日', completed: 8, overdue: 0 },
]

const abnormalData = [
  { name: '设备故障', value: 35, color: '#3b82f6' },
  { name: '安全隐患', value: 18, color: '#f59e0b' },
  { name: '环境问题', value: 12, color: '#10b981' },
  { name: '质量问题', value: 8, color: '#8b5cf6' },
  { name: '其他', value: 5, color: '#64748b' },
]

const equipmentStatusData = [
  { name: '正常运行', value: 156, color: '#10b981' },
  { name: '闲置', value: 32, color: '#64748b' },
  { name: '维护中', value: 18, color: '#3b82f6' },
  { name: '故障', value: 8, color: '#ef4444' },
  { name: '已报废', value: 12, color: '#94a3b8' },
]

const monthlyData = [
  { month: '1月', rate: 85, total: 520, completed: 442 },
  { month: '2月', rate: 88, total: 480, completed: 422 },
  { month: '3月', rate: 92, total: 550, completed: 506 },
  { month: '4月', rate: 90, total: 580, completed: 522 },
  { month: '5月', rate: 87, total: 610, completed: 531 },
  { month: '6月', rate: 89, total: 630, completed: 561 },
]

function Bar({ width, height, fill, label }: { width: number; height: number; fill: string; label: string }) {
  return (
    <div className="flex flex-col items-center gap-1" style={{ width }}>
      <div
        style={{ height, backgroundColor: fill, width: '60%' }}
        className="rounded-t-md transition-all hover:opacity-80"
        title={label}
      />
    </div>
  )
}

function DonutChart({ data }: { data: { name: string; value: number; color: string }[] }) {
  const total = data.reduce((s, d) => s + d.value, 0)
  let cumulative = 0
  return (
    <div className="flex flex-wrap items-center gap-6">
      <svg width="160" height="160" viewBox="0 0 42 42" className="flex-shrink-0">
        <circle cx="21" cy="21" r="15.9155" fill="#e2e8f0" />
        {data.map((d, i) => {
          const percentage = (d.value / total) * 100
          const offset = 25 - (cumulative / total) * 100
          cumulative += d.value
          return (
            <circle
              key={i}
              cx="21"
              cy="21"
              r="15.9155"
              fill="transparent"
              stroke={d.color}
              strokeWidth="6"
              strokeDasharray={`${percentage} ${100 - percentage}`}
              strokeDashoffset={offset}
              transform="rotate(-90 21 21)"
            />
          )
        })}
        <text x="21" y="20" textAnchor="middle" className="text-[4px] fill-slate-500">合计</text>
        <text x="21" y="25" textAnchor="middle" className="text-[6px] fill-slate-800 font-bold">{total}</text>
      </svg>
      <div className="space-y-2 flex-1">
        {data.map((d, i) => (
          <div key={i} className="flex items-center gap-2 text-sm">
            <span style={{ backgroundColor: d.color }} className="w-3 h-3 rounded-full inline-block" />
            <span className="text-slate-700 flex-1">{d.name}</span>
            <span className="font-medium text-slate-800">{d.value}</span>
            <span className="text-xs text-slate-500">{Math.round((d.value / total) * 100)}%</span>
          </div>
        ))}
      </div>
    </div>
  )
}

export default function AnalyticsPage() {
  const maxCompleted = Math.max(...trendData.map((d) => d.completed))
  const chartHeight = 180

  return (
    <div className="flex flex-col gap-6 p-6">
      <div>
        <h1 className="text-2xl font-semibold text-slate-800">数据分析</h1>
        <p className="text-sm text-slate-500 mt-0.5">统计平台的各项运营指标</p>
      </div>

      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">今日待检任务</CardTitle>
            <ClipboardList className="h-4 w-4 text-slate-500" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-slate-800">24</div>
            <p className="text-xs text-slate-500">较昨日 +3</p>
          </CardContent>
        </Card>
        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">本周完成率</CardTitle>
            <CheckCircle className="h-4 w-4 text-slate-500" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-slate-800">87.5%</div>
            <p className="text-xs text-slate-500">较上周 +5.2%</p>
          </CardContent>
        </Card>
        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">待处理异常</CardTitle>
            <AlertTriangle className="h-4 w-4 text-slate-500" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-slate-800">8</div>
            <p className="text-xs text-red-600">3项紧急</p>
          </CardContent>
        </Card>
        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">设备完好率</CardTitle>
            <Cog className="h-4 w-4 text-slate-500" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-slate-800">96.2%</div>
            <p className="text-xs text-slate-500">目标 95%</p>
          </CardContent>
        </Card>
      </div>

      <div className="grid gap-6 lg:grid-cols-2">
        <Card>
          <CardHeader>
            <CardTitle>本周任务完成趋势</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="flex items-end justify-between gap-2" style={{ height: chartHeight }}>
              {trendData.map((d) => {
                const completedH = (d.completed / maxCompleted) * (chartHeight - 40)
                const overdueH = (d.overdue / maxCompleted) * (chartHeight - 40)
                return (
                  <div key={d.date} className="flex-1 flex flex-col items-center justify-end h-full">
                    <div className="text-xs text-slate-500 mb-2">{d.completed}</div>
                    <div className="flex items-end gap-1 w-full justify-center" style={{ height: chartHeight - 30 }}>
                      <Bar width={18} height={completedH} fill="#3b82f6" label="已完成" />
                      <Bar width={18} height={overdueH} fill="#ef4444" label="逾期" />
                    </div>
                  </div>
                )
              })}
            </div>
            <div className="flex items-center justify-center gap-6 text-xs mt-4 pt-4 border-t border-slate-100">
              <div className="flex items-center gap-1.5">
                <span className="w-3 h-3 bg-blue-500 rounded-sm" />
                <span className="text-slate-600">已完成</span>
              </div>
              <div className="flex items-center gap-1.5">
                <span className="w-3 h-3 bg-red-500 rounded-sm" />
                <span className="text-slate-600">逾期</span>
              </div>
            </div>
            <div className="flex items-center justify-between text-xs mt-2 text-slate-500">
              {trendData.map((d) => (
                <span key={d.date} className="flex-1 text-center">{d.date}</span>
              ))}
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>异常类型分布</CardTitle>
          </CardHeader>
          <CardContent>
            <DonutChart data={abnormalData} />
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>设备状态分布</CardTitle>
          </CardHeader>
          <CardContent>
            <DonutChart data={equipmentStatusData} />
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>月度完成率</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-3">
              {monthlyData.map((m) => (
                <div key={m.month} className="flex items-center gap-3">
                  <span className="w-10 text-sm text-slate-600">{m.month}</span>
                  <div className="flex-1 h-3 bg-slate-100 rounded-full overflow-hidden">
                    <div
                      className="h-full bg-gradient-to-r from-blue-500 to-blue-600 rounded-full transition-all"
                      style={{ width: `${m.rate}%` }}
                    />
                  </div>
                  <span className="w-16 text-sm text-right font-medium text-slate-700">{m.rate}%</span>
                  <span className="w-20 text-xs text-slate-500">{m.completed}/{m.total}</span>
                </div>
              ))}
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  )
}
