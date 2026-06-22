import { useState } from 'react'
import { Link, useParams } from 'react-router-dom'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import { Button } from '@/components/ui/button'
import { ArrowLeft, Camera, CheckCircle2, XCircle, Upload } from 'lucide-react'

const checkItems = [
  { id: 1, name: '检查设备外观是否正常', description: '检查是否有破损、变形、松动等现象' },
  { id: 2, name: '检查温度是否正常', description: '测量电机、轴承等关键部位温度' },
  { id: 3, name: '检查压力表读数', description: '确认压力在正常工作范围内' },
  { id: 4, name: '检查油位是否正常', description: '观察油位指示器，确认在最高最低刻度之间' },
  { id: 5, name: '检查运行是否有异响', description: '开机运行 3 分钟，听是否有异常声音' },
]

export default function TaskDetailPage() {
  const { id } = useParams()
  const [results, setResults] = useState<Record<string, 'pass' | 'fail' | null>>({})
  const [notes, setNotes] = useState('')
  const [photos, setPhotos] = useState<string[]>([])

  const setResult = (itemId: string, result: 'pass' | 'fail') => {
    setResults((prev) => ({ ...prev, [itemId]: result }))
  }

  const completedItems = Object.values(results).filter((r) => r !== null).length
  const allCompleted = completedItems === checkItems.length

  return (
    <div className="flex flex-col gap-4 p-6 max-w-4xl mx-auto">
      <Link to="/my-tasks" className="inline-flex items-center gap-1 text-slate-500 hover:text-slate-800 text-sm w-fit">
        <ArrowLeft className="w-4 h-4" />
        返回任务列表
      </Link>

      <Card>
        <CardHeader className="pb-4">
          <div className="flex flex-wrap items-start justify-between gap-4">
            <div>
              <CardTitle className="text-xl">
                任务 # {id} — 空压机A
              </CardTitle>
              <p className="text-sm text-slate-500 mt-1">
                设备编号: EQ-001 · 计划时间: 2024-06-15 09:00 · 负责人: 张三
              </p>
            </div>
            <Badge className="bg-blue-100 text-blue-800">待点检</Badge>
          </div>
        </CardHeader>

        <CardContent className="space-y-6">
          <div>
            <h3 className="text-base font-semibold mb-3 text-slate-800">
              点检项目 <span className="text-sm font-normal text-slate-500">({completedItems}/{checkItems.length})</span>
            </h3>
            <div className="space-y-2">
              {checkItems.map((item) => {
                const res = results[item.id]
                return (
                  <div
                    key={item.id}
                    className={`p-4 border rounded-lg transition-colors ${res === 'pass' ? 'bg-green-50 border-green-200' : res === 'fail' ? 'bg-red-50 border-red-200' : 'bg-white border-slate-200'}`}
                  >
                    <div className="flex items-start justify-between gap-3">
                      <div className="flex-1">
                        <div className="font-medium text-slate-800">{item.name}</div>
                        <div className="text-sm text-slate-500 mt-0.5">{item.description}</div>
                      </div>
                      <div className="flex items-center gap-2 flex-shrink-0">
                        <button
                          onClick={() => setResult(String(item.id), 'pass')}
                          className={`p-2 rounded-md border transition-colors ${res === 'pass' ? 'bg-green-500 text-white border-green-500' : 'bg-white text-slate-500 border-slate-200 hover:bg-green-50 hover:border-green-300'}`}
                        >
                          <CheckCircle2 className="w-4 h-4" />
                        </button>
                        <button
                          onClick={() => setResult(String(item.id), 'fail')}
                          className={`p-2 rounded-md border transition-colors ${res === 'fail' ? 'bg-red-500 text-white border-red-500' : 'bg-white text-slate-500 border-slate-200 hover:bg-red-50 hover:border-red-300'}`}
                        >
                          <XCircle className="w-4 h-4" />
                        </button>
                      </div>
                    </div>
                  </div>
                )
              })}
            </div>
          </div>

          <div>
            <h3 className="text-base font-semibold mb-3 text-slate-800">现场照片</h3>
            <div className="grid grid-cols-2 sm:grid-cols-4 gap-3">
              {photos.map((p, i) => (
                <div key={i} className="aspect-square border border-slate-200 rounded-lg overflow-hidden relative">
                  <div className="w-full h-full bg-gradient-to-br from-slate-200 to-slate-400 flex items-center justify-center text-white text-sm">
                    照片 {i + 1}
                  </div>
                  <button
                    onClick={() => setPhotos(photos.filter((_, idx) => idx !== i))}
                    className="absolute top-1 right-1 bg-white/90 rounded-md p-1 text-slate-600 hover:text-red-600"
                  >
                    ✕
                  </button>
                </div>
              ))}
              <button
                onClick={() => setPhotos([...photos, `photo_${Date.now()}`])}
                className="aspect-square border border-dashed border-slate-300 rounded-lg flex flex-col items-center justify-center text-slate-400 hover:text-blue-600 hover:border-blue-400 hover:bg-blue-50 transition-colors"
              >
                <Camera className="w-8 h-8" />
                <span className="text-xs mt-1">拍照上传</span>
              </button>
            </div>
          </div>

          <div>
            <h3 className="text-base font-semibold mb-3 text-slate-800">备注说明</h3>
            <textarea
              value={notes}
              onChange={(e) => setNotes(e.target.value)}
              placeholder="记录点检过程中的发现..."
              className="w-full h-24 p-3 border border-slate-200 rounded-lg text-sm resize-none focus:border-blue-400 focus:ring-2 focus:ring-blue-100 outline-none"
            />
          </div>

          <div className="flex justify-end gap-2 pt-2 border-t border-slate-200">
            <Button variant="outline">保存草稿</Button>
            <Button disabled={!allCompleted} className={!allCompleted ? 'opacity-50 cursor-not-allowed' : ''}>
              <Upload className="w-4 h-4 mr-1.5" />
              提交点检记录
            </Button>
          </div>
        </CardContent>
      </Card>
    </div>
  )
}
