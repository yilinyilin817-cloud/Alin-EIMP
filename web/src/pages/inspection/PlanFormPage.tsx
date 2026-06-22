import { useState } from 'react'
import { Link } from 'react-router-dom'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { ArrowLeft, Plus, Trash2 } from 'lucide-react'

const equipmentOptions = [
  { id: 1, code: 'EQ-001', name: '空压机A' },
  { id: 2, code: 'EQ-002', name: '空压机B' },
  { id: 3, code: 'EQ-003', name: '冷却泵' },
  { id: 4, code: 'EQ-004', name: '配电柜' },
  { id: 5, code: 'EQ-005', name: '传送带' },
]

const itemTemplates = [
  '检查设备外观是否正常',
  '检查温度是否正常',
  '检查压力表读数',
  '检查油位是否正常',
  '检查运行是否有异响',
  '检查振动是否正常',
  '检查电气连接是否可靠',
  '检查安全装置是否有效',
]

export default function PlanFormPage() {
  const [name, setName] = useState('')
  const [type, setType] = useState('daily')
  const [startDate, setStartDate] = useState('')
  const [endDate, setEndDate] = useState('')
  const [selectedEquipment, setSelectedEquipment] = useState<number[]>([])
  const [selectedItems, setSelectedItems] = useState<string[]>([])
  const [customItem, setCustomItem] = useState('')
  const [checkItems, setCheckItems] = useState<string[]>(itemTemplates)

  const toggleEquipment = (id: number) => {
    setSelectedEquipment((prev) =>
      prev.includes(id) ? prev.filter((e) => e !== id) : [...prev, id]
    )
  }

  const toggleItem = (item: string) => {
    setSelectedItems((prev) =>
      prev.includes(item) ? prev.filter((i) => i !== item) : [...prev, item]
    )
  }

  const addCustomItem = () => {
    if (customItem.trim()) {
      setCheckItems([...checkItems, customItem.trim()])
      setCustomItem('')
    }
  }

  const removeItem = (item: string) => {
    setCheckItems(checkItems.filter((i) => i !== item))
    setSelectedItems(selectedItems.filter((i) => i !== item))
  }

  return (
    <div className="flex flex-col gap-4 p-6 max-w-4xl mx-auto">
      <Link to="/inspection/plans" className="inline-flex items-center gap-1 text-slate-500 hover:text-slate-800 text-sm w-fit">
        <ArrowLeft className="w-4 h-4" />
        返回计划列表
      </Link>

      <div>
        <h1 className="text-2xl font-semibold text-slate-800">新建点检计划</h1>
        <p className="text-sm text-slate-500 mt-0.5">配置计划内容和检查项</p>
      </div>

      <Card>
        <CardHeader>
          <CardTitle className="text-base">基本信息</CardTitle>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="grid gap-4 md:grid-cols-2">
            <div>
              <label className="block text-sm font-medium text-slate-700 mb-1.5">
                计划名称 <span className="text-red-500">*</span>
              </label>
              <input
                type="text"
                value={name}
                onChange={(e) => setName(e.target.value)}
                placeholder="例如：空压机每日点检"
                className="w-full h-10 px-3 border border-slate-200 rounded-md text-sm focus:border-blue-400 focus:ring-2 focus:ring-blue-100 outline-none"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-slate-700 mb-1.5">
                计划类型 <span className="text-red-500">*</span>
              </label>
              <select
                value={type}
                onChange={(e) => setType(e.target.value)}
                className="w-full h-10 px-3 border border-slate-200 rounded-md text-sm bg-white focus:border-blue-400 focus:ring-2 focus:ring-blue-100 outline-none"
              >
                <option value="daily">每日点检</option>
                <option value="weekly">每周点检</option>
                <option value="monthly">每月点检</option>
                <option value="custom">自定义周期</option>
                <option value="temporary">临时任务</option>
              </select>
            </div>
          </div>

          <div className="grid gap-4 md:grid-cols-2">
            <div>
              <label className="block text-sm font-medium text-slate-700 mb-1.5">
                开始日期 <span className="text-red-500">*</span>
              </label>
              <input
                type="date"
                value={startDate}
                onChange={(e) => setStartDate(e.target.value)}
                className="w-full h-10 px-3 border border-slate-200 rounded-md text-sm focus:border-blue-400 focus:ring-2 focus:ring-blue-100 outline-none"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-slate-700 mb-1.5">
                结束日期 <span className="text-slate-400 text-xs">(可选，长期计划留空)</span>
              </label>
              <input
                type="date"
                value={endDate}
                onChange={(e) => setEndDate(e.target.value)}
                className="w-full h-10 px-3 border border-slate-200 rounded-md text-sm focus:border-blue-400 focus:ring-2 focus:ring-blue-100 outline-none"
              />
            </div>
          </div>
        </CardContent>
      </Card>

      <Card>
        <CardHeader>
          <CardTitle className="text-base flex items-center justify-between">
            <span>选择设备 <span className="text-slate-400 text-xs font-normal">({selectedEquipment.length}/{equipmentOptions.length} 台)</span></span>
          </CardTitle>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
            {equipmentOptions.map((eq) => (
              <label
                key={eq.id}
                className={`flex items-center gap-3 p-3 border rounded-lg cursor-pointer transition-colors ${selectedEquipment.includes(eq.id) ? 'border-blue-500 bg-blue-50' : 'border-slate-200 hover:bg-slate-50'}`}
              >
                <input
                  type="checkbox"
                  checked={selectedEquipment.includes(eq.id)}
                  onChange={() => toggleEquipment(eq.id)}
                  className="w-4 h-4 text-blue-600"
                />
                <div className="flex-1">
                  <div className="text-sm font-medium text-slate-800">{eq.name}</div>
                  <div className="text-xs text-slate-500">{eq.code}</div>
                </div>
              </label>
            ))}
          </div>
        </CardContent>
      </Card>

      <Card>
        <CardHeader>
          <CardTitle className="text-base flex items-center justify-between">
            <span>检查项目 <span className="text-slate-400 text-xs font-normal">({selectedItems.length} 项)</span></span>
          </CardTitle>
        </CardHeader>
        <CardContent className="space-y-3">
          <div className="flex items-center gap-2">
            <input
              type="text"
              value={customItem}
              onChange={(e) => setCustomItem(e.target.value)}
              placeholder="输入自定义检查项..."
              onKeyDown={(e) => {
                if (e.key === 'Enter') {
                  e.preventDefault()
                  addCustomItem()
                }
              }}
              className="flex-1 h-10 px-3 border border-slate-200 rounded-md text-sm focus:border-blue-400 focus:ring-2 focus:ring-blue-100 outline-none"
            />
            <Button onClick={addCustomItem} className="gap-1">
              <Plus className="w-4 h-4" />
              添加
            </Button>
          </div>

          <div className="space-y-2">
            {checkItems.map((item) => (
              <label
                key={item}
                className={`flex items-center gap-3 p-3 border rounded-lg cursor-pointer transition-colors ${selectedItems.includes(item) ? 'border-green-500 bg-green-50' : 'border-slate-200 hover:bg-slate-50'}`}
              >
                <input
                  type="checkbox"
                  checked={selectedItems.includes(item)}
                  onChange={() => toggleItem(item)}
                  className="w-4 h-4 text-green-600"
                />
                <span className="flex-1 text-sm text-slate-800">{item}</span>
                <button
                  onClick={(e) => {
                    e.preventDefault()
                    removeItem(item)
                  }}
                  className="p-1 text-slate-400 hover:text-red-500 rounded-md"
                >
                  <Trash2 className="w-4 h-4" />
                </button>
              </label>
            ))}
          </div>

          <div className="flex gap-2 pt-2">
            <Button
              variant="outline"
              onClick={() => setSelectedItems(checkItems)}
              className="flex-1"
            >
              全选
            </Button>
            <Button variant="outline" onClick={() => setSelectedItems([])} className="flex-1">
              清空
            </Button>
          </div>
        </CardContent>
      </Card>

      <div className="flex justify-end gap-2">
        <Link to="/inspection/plans">
          <Button variant="outline">取消</Button>
        </Link>
        <Button>保存并启用</Button>
        <Button variant="outline">另存为草稿</Button>
      </div>
    </div>
  )
}
