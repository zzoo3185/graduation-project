<template>
  <div class="admin-dataset-container">
    <!-- 顶部导航栏 -->
    <div class="top-nav">
      <div class="nav-left">
        <div class="logo-section">
          <div class="logo">📊</div>
          <div class="brand">
            <h1>数据管理系统</h1>
            <span class="version">v2.0</span>
          </div>
        </div>
      </div>
      <div class="nav-right">
        <div class="stats-overview">
          <div class="stat-item">
            <span class="stat-value">{{ totalCount }}</span>
            <span class="stat-name">总记录</span>
          </div>
          <div class="stat-divider"></div>
          <div class="stat-item">
            <span class="stat-value">{{ fields.length }}</span>
            <span class="stat-name">字段</span>
          </div>
        </div>
      </div>
    </div>

    <!-- 主内容区域 -->
    <div class="main-content">
      <!-- 侧边栏 -->
      <div class="sidebar">
        <div class="sidebar-section">
          <h3>🔍 搜索筛选</h3>
          <div class="search-box">
            <input type="text" v-model="searchQuery" placeholder="搜索数据..." class="search-input" @input="handleSearch">
            <button v-if="searchQuery" class="search-clear" @click="searchQuery = ''">×</button>
          </div>
          <div v-if="searchQuery" class="search-results">
            找到 {{ sortedAndFilteredDatasets.length }} 条结果
          </div>
        </div>
      </div>

      <!-- 内容主体 -->
      <div class="content-main">
        <!-- 数据表格卡片 -->
        <div class="data-card" v-if="displayFields.length > 0">
          <div class="card-header">
            <h2>📋 数据列表</h2>
            <div class="table-actions">
              <button class="header-action-btn" @click="showAddModal = true">
                ➕ 新增数据
              </button>
              <button class="header-action-btn secondary" @click="toggleShowAllColumns" v-if="fields.length > 8">
                {{ showAllColumns ? '🔄 显示前8列' : '📋 显示全部列' }}
              </button>
            </div>
          </div>

          <div class="table-container">
            <table class="modern-table">
              <thead>
                <tr>
                  <th @click="sortBy('id')" class="sortable-col id-col">
                    <div class="col-header">
                      <span class="col-icon">🆔</span>
                      <span>ID</span>
                      <span class="sort-indicator" v-if="sortField === 'id'">
                        {{ sortOrder === 'asc' ? '↑' : '↓' }}
                      </span>
                    </div>
                  </th>
                  <th v-for="field in displayFields" :key="field.field" @click="sortBy(field.field)"
                    class="sortable-col">
                    <div class="col-header">
                      <span class="col-icon">{{ field.data_type === 'image' ? '🖼️' : field.data_type === 'image_url' ?
                        '🖼️' : field.data_type ===
                          'video_url' ? '🎬' : field.data_type === 'float' ? '🔢' : field.data_type === 'int' ? '📊' :
                            '📝' }}</span>
                      <span>{{ field.display_name }}</span>
                      <span class="sort-indicator" v-if="sortField === field.field">
                        {{ sortOrder === 'asc' ? '↑' : '↓' }}
                      </span>
                    </div>
                  </th>
                  <th class="action-col">
                    <div class="col-header">
                      <span class="col-icon">⚡</span>
                      <span>操作</span>
                    </div>
                  </th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="(item, index) in sortedAndFilteredDatasets" :key="item.id" class="table-row">
                  <td class="id-cell">
                    <div class="id-tag">#{{ item.id }}</div>
                  </td>
                  <td v-for="field in displayFields" :key="field.field" class="data-cell">
                    <!-- 图片类型 -->
                    <div v-if="field.data_type === 'image'" class="cell-content">
                      <div v-if="item[field.field]" class="image-cell">
                        <img :src="item[field.field]" alt="图片" class="cell-image">
                        <div class="image-info">图片</div>
                      </div>
                      <div v-else class="empty-cell">
                        <span class="empty-icon">🖼️</span>
                        <span>无图片</span>
                      </div>
                    </div>
                    <!-- 图片URL类型 -->
                    <div v-else-if="field.data_type === 'image_url'" class="cell-content">
                      <div v-if="item[field.field]" class="image-cell">
                        <img :src="item[field.field]" alt="图片" class="cell-image">
                        <div class="image-info">图片</div>
                      </div>
                      <div v-else class="empty-cell">
                        <span class="empty-icon">🖼️</span>
                        <span>无图片</span>
                      </div>
                    </div>
                    <!-- 视频类型 -->
                    <div v-else-if="field.data_type === 'video_url'" class="cell-content">
                      <div v-if="item[field.field]" class="video-cell">
                        <video :src="item[field.field]" controls class="cell-video" preload="metadata"></video>
                        <div class="video-info">视频</div>
                      </div>
                      <div v-else class="empty-cell">
                        <span class="empty-icon">🎬</span>
                        <span>无视频</span>
                      </div>
                    </div>
                    <!-- 文本类型 -->
                    <div v-else class="cell-content">
                      <div class="text-cell">
                        {{ item[field.field] || '-' }}
                      </div>
                    </div>
                  </td>
                  <td class="action-cell">
                    <div class="action-buttons">
                      <button class="action-btn edit-action" @click="editItem(item)">
                        ✏️
                      </button>
                      <button class="action-btn delete-action" @click="deleteItem(item.id)">
                        🗑️
                      </button>
                    </div>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>

          <!-- 分页器 -->
          <div class="pagination-wrapper" v-if="totalPages > 1">
            <div class="pagination-info">
              第 {{ currentPage }} 页 / 共 {{ totalPages }} 页 ({{ totalCount }} 条记录)
            </div>
            <div class="pagination-controls">
              <button class="page-btn" @click="prevPage" :disabled="currentPage <= 1">
                ← 上一页
              </button>
              <button class="page-btn" @click="nextPage" :disabled="currentPage >= totalPages">
                下一页 →
              </button>
            </div>
          </div>
        </div>

        <!-- 空状态 -->
        <div v-if="sortedAndFilteredDatasets.length === 0 && !loading" class="empty-card">
          <div class="empty-content">
            <div class="empty-illustration">
              <span class="empty-emoji" v-if="searchQuery">🔍</span>
              <span class="empty-emoji" v-else>📂</span>
            </div>
            <h3 v-if="searchQuery">没有找到匹配的数据</h3>
            <h3 v-else>还没有数据</h3>
            <p v-if="searchQuery">尝试修改搜索关键词</p>
            <p v-else>点击"新增数据"开始添加内容</p>
            <button v-if="!searchQuery" class="empty-action-btn" @click="showAddModal = true">
              ➕ 新增第一条数据
            </button>
          </div>
        </div>

        <!-- 加载状态 -->
        <div v-if="loading" class="loading-card">
          <div class="loading-content">
            <div class="loading-spinner"></div>
            <h3>加载中...</h3>
            <p>正在获取数据</p>
          </div>
        </div>
      </div>
    </div>

    <!-- 模态框 -->
    <div v-if="showAddModal || showEditModal" class="modal-overlay" @click="closeModal">
      <div class="modal-card" @click.stop>
        <div class="modal-header">
          <div class="modal-title">
            <span class="modal-emoji">{{ showAddModal ? '➕' : '✏️' }}</span>
            <h3>{{ showAddModal ? '新增数据' : '编辑数据' }}</h3>
          </div>
          <button class="modal-close-btn" @click="closeModal">×</button>
        </div>

        <div class="modal-body">
          <form @submit.prevent="submitForm" class="form-container">
            <div class="form-grid">
              <div v-for="field in fields" :key="field.field" class="form-group">
                <label class="form-label">
                  <span class="label-icon">{{ field.data_type === 'image' ? '🖼️' : field.data_type === 'image_url' ?
                    '🖼️' : field.data_type === 'video_url'
                      ? '🎬' : field.data_type === 'float' ? '🔢' : field.data_type === 'int' ? '📊' : '📝' }}</span>
                  <span class="label-text">{{ field.display_name }}</span>
                  <span
                    v-if="field.data_type !== 'image_url' && field.data_type !== 'video_url' && field.data_type !== 'image'"
                    class="required">*</span>
                </label>
                <div class="input-container">
                  <!-- 图片上传字段 -->
                  <template v-if="field.data_type === 'image'">
                    <input type="file" :ref="el => imageFileRefs[field.field] = el"
                      @change="handleImageChange($event, field.field)" accept="image/*" class="file-input" />
                    <div v-if="imagePreviewUrls[field.field]" class="image-preview-container">
                      <img :src="imagePreviewUrls[field.field]" alt="预览图" class="preview-image" />
                      <button type="button" class="btn-clear-image" @click="clearImage(field.field)">
                        <span>✕</span>
                      </button>
                    </div>
                  </template>

                  <!-- 普通输入字段 -->
                  <template v-else>
                    <input :type="getInputType(field.data_type)" v-model="formData[field.field]"
                      :placeholder="`输入${field.display_name}`"
                      :required="field.data_type !== 'image_url' && field.data_type !== 'video_url' && field.data_type !== 'image'"
                      class="form-input">
                    <span class="input-hint">{{ field.data_type === 'image_url' ? '图片链接地址' : field.data_type ===
                      'video_url' ? '视频链接地址' : field.data_type === 'float' ? '小数类型' : field.data_type === 'int' ? '整数类型'
                        :
                        '文本类型' }}</span>
                  </template>
                </div>
              </div>
            </div>

            <div class="form-actions">
              <button type="button" class="btn btn-secondary" @click="closeModal">
                取消
              </button>
              <button type="submit" class="btn btn-primary">
                {{ showAddModal ? '➕ 新增' : '💾 保存' }}
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, reactive, watch, computed } from 'vue'
import http from '@/utils/http'

// 数据状态
const fields = ref([])
const datasets = ref([])
const loading = ref(false)
const currentPage = ref(1)
const totalPages = ref(1)
const totalCount = ref(0)

// 搜索和排序状态
const searchQuery = ref('')
const sortField = ref('')
const sortOrder = ref('asc')
const showAllColumns = ref(false)

// 模态框状态
const showAddModal = ref(false)
const showEditModal = ref(false)
const editingItem = ref(null)
const formData = reactive({})

// 图片上传相关状态
const imageFileRefs = ref({})
const selectedFiles = ref({})
const imagePreviewUrls = ref({})

// 计算显示的字段（限制8列）
const displayFields = computed(() => {
  if (showAllColumns.value || fields.value.length <= 8) {
    return fields.value
  }
  return fields.value.slice(0, 8)
})

// 排序和搜索后的数据集
const sortedAndFilteredDatasets = computed(() => {
  let result = [...datasets.value]

  // 搜索过滤
  if (searchQuery.value.trim()) {
    const query = searchQuery.value.toLowerCase().trim()
    result = result.filter(item => {
      // 搜索 ID
      if (item.id.toString().includes(query)) {
        return true
      }
      // 搜索所有显示字段
      return displayFields.value.some(field => {
        const value = item[field.field]
        if (value == null) return false
        return value.toString().toLowerCase().includes(query)
      })
    })
  }

  // 排序
  if (sortField.value) {
    result.sort((a, b) => {
      let aVal = sortField.value === 'id' ? a.id : a[sortField.value]
      let bVal = sortField.value === 'id' ? b.id : b[sortField.value]

      // 处理空值
      if (aVal == null) aVal = ''
      if (bVal == null) bVal = ''

      // 数字排序
      if (typeof aVal === 'number' && typeof bVal === 'number') {
        return sortOrder.value === 'asc' ? aVal - bVal : bVal - aVal
      }

      // 字符串排序
      aVal = aVal.toString().toLowerCase()
      bVal = bVal.toString().toLowerCase()

      if (sortOrder.value === 'asc') {
        return aVal.localeCompare(bVal)
      } else {
        return bVal.localeCompare(aVal)
      }
    })
  }

  return result
})

// 排序方法
const sortBy = (field) => {
  if (sortField.value === field) {
    // 切换排序顺序
    sortOrder.value = sortOrder.value === 'asc' ? 'desc' : 'asc'
  } else {
    // 新字段，默认升序
    sortField.value = field
    sortOrder.value = 'asc'
  }
}

// 搜索方法
const handleSearch = () => {
  // 搜索时重置到第一页
  currentPage.value = 1
}

// 切换显示所有列
const toggleShowAllColumns = () => {
  showAllColumns.value = !showAllColumns.value
}

// 获取字段信息
const getFields = async () => {
  try {
    const response = await http.get('/api/dataset/fields/')
    fields.value = response.data
    console.log('字段信息:', fields.value)
  } catch (error) {
    console.error('获取字段信息失败:', error)
    alert('获取字段信息失败')
  }
}

// 获取数据集列表
const getDatasets = async (page = 1) => {
  loading.value = true
  try {
    const response = await http.get(`/api/dataset/dataset/?page=${page}`)
    datasets.value = response.data.results
    totalCount.value = response.data.count
    currentPage.value = page
    totalPages.value = Math.ceil(totalCount.value / 10) // 假设每页10条
    console.log('数据集列表:', response.data)
  } catch (error) {
    console.error('获取数据集失败:', error)
    alert('获取数据集失败')
  } finally {
    loading.value = false
  }
}

// 添加数据
const addItem = async () => {
  try {
    const hasImageFields = fields.value.some(field => field.data_type === 'image')

    if (hasImageFields) {
      // 如果有图片字段，使用FormData
      const formDataObj = new FormData()

      fields.value.forEach(field => {
        if (field.data_type === 'image') {
          const file = selectedFiles.value[field.field]
          if (file) {
            formDataObj.append(field.field, file)
          }
        } else {
          const value = formData[field.field]
          if (value !== undefined && value !== null && value !== '') {
            formDataObj.append(field.field, value)
          }
        }
      })

      const response = await http.post('/api/dataset/dataset/', formDataObj)
      console.log('添加成功:', response.data)
    } else {
      // 普通JSON数据
      const processedData = processFormData(formData)
      const response = await http.post('/api/dataset/dataset/', processedData)
      console.log('添加成功:', response.data)
    }

    await getDatasets(currentPage.value)
    closeModal()
    alert('添加成功')
  } catch (error) {
    console.error('添加失败:', error)
    alert('添加失败')
  }
}

// 更新数据
const updateItem = async () => {
  try {
    const hasImageFields = fields.value.some(field => field.data_type === 'image')

    if (hasImageFields) {
      // 如果有图片字段，使用FormData
      const formDataObj = new FormData()

      fields.value.forEach(field => {
        if (field.data_type === 'image') {
          const file = selectedFiles.value[field.field]
          if (file) {
            formDataObj.append(field.field, file)
          }
          // 如果没有新文件但有现有图片URL，保持原样（不需要特殊处理）
        } else {
          const value = formData[field.field]
          if (value !== undefined && value !== null && value !== '') {
            formDataObj.append(field.field, value)
          }
        }
      })

      const response = await http.put(`/api/dataset/dataset/${editingItem.value.id}/`, formDataObj)
      console.log('更新成功:', response.data)
    } else {
      // 普通JSON数据
      const processedData = processFormData(formData)
      const response = await http.put(`/api/dataset/dataset/${editingItem.value.id}/`, processedData)
      console.log('更新成功:', response.data)
    }

    await getDatasets(currentPage.value)
    closeModal()
    alert('更新成功')
  } catch (error) {
    console.error('更新失败:', error)
    alert('更新失败')
  }
}

// 删除数据
const deleteItem = async (id) => {
  if (!confirm('确定要删除这条数据吗？')) {
    return
  }

  try {
    await http.delete(`/api/dataset/dataset/${id}/`)
    console.log('删除成功')
    await getDatasets(currentPage.value)
    alert('删除成功')
  } catch (error) {
    console.error('删除失败:', error)
    alert('删除失败')
  }
}

// 编辑数据
const editItem = (item) => {
  editingItem.value = item
  // 清空表单数据并填充当前项数据
  Object.keys(formData).forEach(key => delete formData[key])
  clearAllImages()

  fields.value.forEach(field => {
    if (field.data_type === 'image') {
      // 对于图片字段，如果有现有图片URL，显示预览
      if (item[field.field]) {
        imagePreviewUrls.value[field.field] = item[field.field]
      }
    } else {
      formData[field.field] = item[field.field] || ''
    }
  })
  showEditModal.value = true
}

// 提交表单
const submitForm = () => {
  if (showAddModal.value) {
    addItem()
  } else if (showEditModal.value) {
    updateItem()
  }
}

// 关闭模态框
const closeModal = () => {
  showAddModal.value = false
  showEditModal.value = false
  editingItem.value = null
  // 清空表单数据
  Object.keys(formData).forEach(key => delete formData[key])
  // 清空图片相关数据
  clearAllImages()
}

// 处理图片文件选择
const handleImageChange = (event, fieldName) => {
  const file = event.target.files[0]
  if (file) {
    selectedFiles.value[fieldName] = file
    // 创建预览URL
    imagePreviewUrls.value[fieldName] = URL.createObjectURL(file)
  }
}

// 清除单个图片
const clearImage = (fieldName) => {
  selectedFiles.value[fieldName] = null
  if (imagePreviewUrls.value[fieldName]) {
    URL.revokeObjectURL(imagePreviewUrls.value[fieldName])
    imagePreviewUrls.value[fieldName] = null
  }
  if (imageFileRefs.value[fieldName]) {
    imageFileRefs.value[fieldName].value = ''
  }
}

// 清除所有图片
const clearAllImages = () => {
  Object.keys(imagePreviewUrls.value).forEach(fieldName => {
    if (imagePreviewUrls.value[fieldName]) {
      URL.revokeObjectURL(imagePreviewUrls.value[fieldName])
    }
  })
  selectedFiles.value = {}
  imagePreviewUrls.value = {}
  Object.values(imageFileRefs.value).forEach(ref => {
    if (ref) ref.value = ''
  })
}

// 根据数据类型返回输入框类型
const getInputType = (dataType) => {
  switch (dataType) {
    case 'float':
    case 'int':
      return 'number'
    case 'image_url':
    case 'video_url':
      return 'url'
    case 'image':
      return 'file'
    default:
      return 'text'
  }
}

// 处理表单数据类型转换
const processFormData = (data) => {
  const processed = {}
  fields.value.forEach(field => {
    const value = data[field.field]
    if (value === undefined || value === null || value === '') {
      // 根据数据类型设置默认值
      if (field.data_type === 'float') {
        processed[field.field] = 0
      } else if (field.data_type === 'int') {
        processed[field.field] = 0
      } else {
        processed[field.field] = ''
      }
    } else {
      // 根据数据类型转换值
      if (field.data_type === 'float') {
        processed[field.field] = parseFloat(value) || 0
      } else if (field.data_type === 'int') {
        processed[field.field] = parseInt(value) || 0
      } else {
        processed[field.field] = String(value)
      }
    }
  })
  return processed
}

// 分页功能
const prevPage = () => {
  if (currentPage.value > 1) {
    getDatasets(currentPage.value - 1)
  }
}

const nextPage = () => {
  if (currentPage.value < totalPages.value) {
    getDatasets(currentPage.value + 1)
  }
}

// 监听showAddModal变化，初始化表单数据
const initFormData = () => {
  Object.keys(formData).forEach(key => delete formData[key])
  fields.value.forEach(field => {
    formData[field.field] = field.data_type === 'float' ? 0 : ''
  })
  // 清空图片相关数据
  clearAllImages()
}

// 组件挂载时获取数据
onMounted(async () => {
  await getFields()
  await getDatasets()
})

// 监听添加模态框状态变化
watch(() => showAddModal.value, (newVal) => {
  if (newVal) {
    initFormData()
  }
})
</script>

<style scoped>
/* 全局样式重置 */
* {
  box-sizing: border-box;
}

/* 主容器 */
.admin-dataset-container {
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  position: relative;
  overflow-x: hidden;
}

/* 顶部导航栏 */
.top-nav {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px 32px;
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.2);
  margin: 24px 24px 0;
  border-radius: 16px;
  color: white;
  box-shadow: 0 8px 32px rgba(31, 38, 135, 0.37);
}

.nav-left {
  display: flex;
  align-items: center;
  gap: 16px;
}

.logo-section {
  display: flex;
  align-items: center;
  gap: 12px;
}

.logo {
  font-size: 48px;
  animation: float 3s ease-in-out infinite;
}

@keyframes float {
  0%, 100% { transform: translateY(0px); }
  50% { transform: translateY(-10px); }
}

.brand h1 {
  margin: 0 0 8px 0;
  font-size: 32px;
  font-weight: 700;
  text-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.brand .version {
  font-size: 16px;
  opacity: 0.9;
  font-weight: 400;
}

.nav-right {
  display: flex;
  align-items: center;
  gap: 20px;
}

.stats-overview {
  display: flex;
  align-items: center;
  gap: 16px;
  background: rgba(255, 255, 255, 0.1);
  padding: 16px 20px;
  border-radius: 16px;
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.stat-item {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.stat-value {
  font-size: 24px;
  font-weight: 700;
  margin-bottom: 4px;
  text-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.stat-name {
  font-size: 12px;
  opacity: 0.8;
  text-transform: uppercase;
  letter-spacing: 1px;
  font-weight: 500;
}

.stat-divider {
  width: 1px;
  height: 30px;
  background: rgba(255, 255, 255, 0.3);
}

/* 主内容区域 */
.main-content {
  display: flex;
  gap: 24px;
  padding: 24px;
  margin-top: 24px;
}

/* 侧边栏 */
.sidebar {
  flex: 0 0 320px;
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.3);
  border-radius: 20px;
  padding: 28px;
  box-shadow: 0 8px 32px rgba(31, 38, 135, 0.37);
  display: flex;
  flex-direction: column;
  gap: 28px;
  height: fit-content;
}

.sidebar-section h3 {
  margin: 0 0 20px 0;
  font-size: 18px;
  font-weight: 700;
  color: #1a202c;
  border-bottom: 2px solid #e2e8f0;
  padding-bottom: 12px;
  display: flex;
  align-items: center;
  gap: 8px;
}

.search-box {
  position: relative;
  margin-bottom: 16px;
}

.search-input {
  width: 100%;
  padding: 16px 40px 16px 16px;
  border: 2px solid #e2e8f0;
  border-radius: 16px;
  font-size: 15px;
  color: #2d3748;
  background: #ffffff;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  box-sizing: border-box;
  font-weight: 500;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.search-input:focus {
  outline: none;
  border-color: #667eea;
  background: #ffffff;
  box-shadow: 0 0 0 4px rgba(102, 126, 234, 0.15), 0 4px 12px rgba(0, 0, 0, 0.15);
  transform: translateY(-1px);
}

.search-clear {
  position: absolute;
  right: 12px;
  top: 50%;
  transform: translateY(-50%);
  background: #f3f4f6;
  border: none;
  border-radius: 50%;
  width: 32px;
  height: 32px;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #6b7280;
  transition: all 0.2s ease;
}

.search-clear:hover {
  background: #e5e7eb;
  color: #374151;
}

.search-results {
  font-size: 14px;
  color: #9ca3af;
  margin-top: 8px;
}



/* 内容主体 */
.content-main {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 24px;
}

/* 数据表格卡片 */
.data-card {
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.3);
  border-radius: 24px;
  overflow: hidden;
  box-shadow: 0 20px 60px rgba(31, 38, 135, 0.37);
  display: flex;
  flex-direction: column;
  position: relative;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 28px 32px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  position: relative;
  overflow: hidden;
}

.card-header::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: linear-gradient(45deg, rgba(255,255,255,0.1) 0%, transparent 50%, rgba(255,255,255,0.1) 100%);
  background-size: 200% 200%;
  animation: shimmer 3s ease-in-out infinite;
}

@keyframes shimmer {
  0%, 100% { background-position: 0% 0%; }
  50% { background-position: 100% 100%; }
}

.card-header h2 {
  margin: 0;
  font-size: 28px;
  font-weight: 800;
  color: white;
  text-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  position: relative;
  z-index: 1;
}

.table-actions {
  display: flex;
  gap: 12px;
  align-items: center;
  position: relative;
  z-index: 2;
}

.header-action-btn {
  padding: 10px 20px;
  border: 2px solid rgba(255, 255, 255, 0.3);
  border-radius: 12px;
  background: rgba(255, 255, 255, 0.2);
  color: white;
  cursor: pointer;
  font-size: 14px;
  font-weight: 600;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  backdrop-filter: blur(10px);
}

.header-action-btn:hover {
  background: rgba(255, 255, 255, 0.3);
  border-color: rgba(255, 255, 255, 0.5);
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
}

.header-action-btn.secondary {
  background: rgba(255, 255, 255, 0.1);
  border-color: rgba(255, 255, 255, 0.2);
}

.header-action-btn.secondary:hover {
  background: rgba(255, 255, 255, 0.2);
}

.modern-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 14px;
}

/* 表头样式 */
.sortable-col {
  background: linear-gradient(135deg, #f7fafc 0%, #edf2f7 100%);
  cursor: pointer;
  user-select: none;
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  position: relative;
  border-bottom: 3px solid #e2e8f0;
}

.sortable-col:hover {
  background: linear-gradient(135deg, #edf2f7 0%, #e2e8f0 100%);
  border-bottom-color: #667eea;
  transform: translateY(-1px);
}

.col-header {
  display: flex;
  align-items: center;
  justify-content: flex-start;
  gap: 10px;
  padding: 20px 18px;
  font-weight: 700;
  color: #2d3748;
  font-size: 15px;
}

.col-icon {
  font-size: 20px;
  filter: drop-shadow(0 1px 2px rgba(0, 0, 0, 0.1));
}

.col-header span {
  font-size: 14px;
  letter-spacing: 0.5px;
}

.sort-indicator {
  font-size: 18px;
  color: #667eea;
  margin-left: auto;
  font-weight: bold;
  text-shadow: 0 1px 2px rgba(0, 0, 0, 0.1);
}

.id-col {
  width: 120px;
}

.action-col {
  width: 160px;
  text-align: center;
}

/* 表格行样式 */
.table-row {
  transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
  border-bottom: 1px solid #f1f5f9;
  position: relative;
}

.table-row:hover {
  background: linear-gradient(135deg, #f7fafc 0%, #edf2f7 100%);
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(0, 0, 0, 0.1);
}

.table-row::before {
  content: '';
  position: absolute;
  left: 0;
  top: 0;
  width: 4px;
  height: 100%;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  transform: scaleY(0);
  transition: transform 0.3s ease;
}

.table-row:hover::before {
  transform: scaleY(1);
}

.table-row:last-child {
  border-bottom: none;
}

/* 单元格样式 */
.id-cell {
  padding: 16px;
  text-align: center;
  width: 120px;
}

.id-tag {
  background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
  color: white;
  padding: 6px 12px;
  border-radius: 12px;
  font-size: 12px;
  font-weight: 700;
  text-shadow: 0 1px 2px rgba(0, 0, 0, 0.1);
}

.data-cell {
  padding: 16px;
  max-width: 200px;
}

/* 媒体内容样式 */
.cell-content {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
}

.image-cell {
  position: relative;
  border-radius: 8px;
  overflow: hidden;
  cursor: pointer;
  transition: all 0.3s ease;
}

.image-cell:hover {
  transform: scale(1.05);
}

.cell-image {
  width: 80px;
  height: 60px;
  object-fit: cover;
  display: block;
}

.image-info {
  position: absolute;
  bottom: 0;
  left: 0;
  width: 100%;
  background: rgba(0, 0, 0, 0.6);
  color: white;
  padding: 4px 8px;
  font-size: 11px;
  font-weight: 500;
  text-align: center;
  border-bottom-left-radius: 8px;
  border-bottom-right-radius: 8px;
}

.video-cell {
  position: relative;
  border-radius: 8px;
  overflow: hidden;
  cursor: pointer;
  transition: all 0.3s ease;
}

.video-cell:hover {
  transform: scale(1.05);
}

.cell-video {
  width: 120px;
  height: 80px;
  border-radius: 8px;
  border: 1px solid #e5e7eb;
}

.video-info {
  position: absolute;
  bottom: 0;
  left: 0;
  width: 100%;
  background: rgba(0, 0, 0, 0.6);
  color: white;
  padding: 4px 8px;
  font-size: 11px;
  font-weight: 500;
  text-align: center;
  border-bottom-left-radius: 8px;
  border-bottom-right-radius: 8px;
}

.text-cell {
  word-wrap: break-word;
  word-break: break-all;
  color: #374151;
  font-size: 14px;
  line-height: 1.5;
}

.empty-cell {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
  color: #9ca3af;
  font-size: 12px;
  padding: 8px;
}

.empty-icon {
  font-size: 24px;
  opacity: 0.5;
}

/* 操作单元格 */
.action-cell {
  padding: 16px;
  text-align: center;
  width: 160px;
}

.action-buttons {
  display: flex;
  justify-content: center;
  gap: 8px;
}

.action-btn {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 40px;
  height: 40px;
  border: none;
  border-radius: 10px;
  cursor: pointer;
  font-size: 18px;
  color: white;
  transition: all 0.3s ease;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.edit-action {
  background: linear-gradient(135deg, #10b981 0%, #059669 100%);
  box-shadow: 0 2px 8px rgba(16, 185, 129, 0.3);
}

.edit-action:hover {
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(16, 185, 129, 0.4);
}

.delete-action {
  background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
  box-shadow: 0 2px 8px rgba(239, 68, 68, 0.3);
}

.delete-action:hover {
  transform: translateY(-1px);
  box-shadow: 0 4px 12px rgba(239, 68, 68, 0.4);
}

/* 分页器 */
.pagination-wrapper {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px 30px;
  background: #f8fafc;
  border-top: 1px solid #e5e7eb;
  border-radius: 0 0 20px 20px;
}

.pagination-info {
  font-size: 14px;
  color: #6b7280;
}

.pagination-controls {
  display: flex;
  gap: 12px;
}

.page-btn {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 40px;
  height: 40px;
  background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%);
  color: #374151;
  border: 2px solid #e5e7eb;
  border-radius: 10px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 600;
  transition: all 0.3s ease;
}

.page-btn:hover:not(:disabled) {
  background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%);
  color: white;
  border-color: #3b82f6;
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(59, 130, 246, 0.3);
}

.page-btn:disabled {
  background: #f9fafb;
  color: #9ca3af;
  cursor: not-allowed;
  border-color: #e5e7eb;
}

/* 空状态 */
.empty-card {
  background: white;
  border-radius: 20px;
  padding: 40px;
  text-align: center;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.1);
  border: 1px dashed #e5e7eb;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 20px;
}

.empty-content {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 16px;
}

.empty-illustration {
  font-size: 64px;
  opacity: 0.6;
}

.empty-emoji {
  font-size: 48px;
}

.empty-card h3 {
  margin: 0 0 12px 0;
  font-size: 24px;
  color: #374151;
  font-weight: 600;
}

.empty-card p {
  margin: 0 0 24px 0;
  color: #6b7280;
  font-size: 16px;
  line-height: 1.6;
  max-width: 400px;
  margin-left: auto;
  margin-right: auto;
}

.empty-action-btn {
  padding: 12px 24px;
  background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%);
  color: white;
  border: none;
  border-radius: 12px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 600;
  transition: all 0.3s ease;
  box-shadow: 0 4px 12px rgba(59, 130, 246, 0.3);
}

.empty-action-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(59, 130, 246, 0.4);
}

/* 加载状态 */
.loading-card {
  background: white;
  border-radius: 20px;
  padding: 40px;
  text-align: center;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.1);
  border: 1px dashed #e5e7eb;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 20px;
}

.loading-content {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
}

.loading-spinner {
  width: 48px;
  height: 48px;
  border: 4px solid #e5e7eb;
  border-top: 4px solid #3b82f6;
  border-radius: 50%;
  animation: spin 1s linear infinite;
  margin: 0 auto 24px;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

.loading-card h3 {
  margin: 0 0 12px 0;
  font-size: 20px;
  color: #374151;
  font-weight: 600;
}

.loading-card p {
  margin: 0;
  color: #6b7280;
  font-size: 14px;
}

/* 模态框 */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  backdrop-filter: blur(8px);
}

.modal-card {
  position: relative;
  background: white;
  border-radius: 20px;
  width: 90%;
  max-width: 700px;
  max-height: 90vh;
  overflow: hidden;
  box-shadow: 0 25px 50px rgba(0, 0, 0, 0.25);
  animation: slideIn 0.3s ease;
  z-index: 1001;
}

@keyframes fadeIn {
  from { opacity: 0; }
  to { opacity: 1; }
}

@keyframes slideIn {
  from { 
    opacity: 0;
    transform: scale(0.9) translateY(20px);
  }
  to { 
    opacity: 1;
    transform: scale(1) translateY(0);
  }
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 24px 30px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
}

.modal-title {
  display: flex;
  align-items: center;
  gap: 12px;
}

.modal-emoji {
  font-size: 24px;
}

.modal-title h3 {
  margin: 0;
  font-size: 20px;
  font-weight: 600;
}

.modal-close-btn {
  background: rgba(255, 255, 255, 0.1);
  border: 2px solid rgba(255, 255, 255, 0.2);
  color: white;
  width: 40px;
  height: 40px;
  border-radius: 50%;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
  font-weight: 600;
  transition: all 0.3s ease;
}

.modal-close-btn:hover {
  background: rgba(255, 255, 255, 0.2);
  border-color: rgba(255, 255, 255, 0.4);
  transform: scale(1.1);
}

.modal-body {
  padding: 30px;
  max-height: calc(90vh - 120px);
  overflow-y: auto;
}

.form-container {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.form-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 20px;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.form-label {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 14px;
  font-weight: 600;
  color: #374151;
}

.label-icon {
  font-size: 16px;
}

.required {
  color: #ef4444;
  font-weight: 700;
}

.input-container {
  position: relative;
}

.form-input {
  width: 100%;
  padding: 14px 16px;
  border: 2px solid #e5e7eb;
  border-radius: 12px;
  font-size: 14px;
  color: #374151;
  background: #f9fafb;
  transition: all 0.3s ease;
  box-sizing: border-box;
}

.form-input:focus {
  outline: none;
  border-color: #667eea;
  background: white;
  box-shadow: 0 0 0 4px rgba(102, 126, 234, 0.1);
}

.input-hint {
  position: absolute;
  right: 12px;
  top: 50%;
  transform: translateY(-50%);
  font-size: 11px;
  color: #9ca3af;
  background: #f3f4f6;
  padding: 2px 6px;
  border-radius: 4px;
  pointer-events: none;
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 16px;
  padding-top: 20px;
  border-top: 2px solid #f3f4f6;
}

.btn {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 12px 24px;
  border: none;
  border-radius: 12px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 600;
  transition: all 0.3s ease;
}

.btn-secondary {
  background: #f3f4f6;
  color: #6b7280;
  border: 2px solid #e5e7eb;
}

.btn-secondary:hover {
  background: #e5e7eb;
  color: #374151;
  transform: translateY(-1px);
}

.btn-primary {
  background: linear-gradient(135deg, #10b981 0%, #059669 100%);
  color: white;
  box-shadow: 0 4px 12px rgba(16, 185, 129, 0.3);
}

.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(16, 185, 129, 0.4);
}

/* 响应式设计 */
@media (max-width: 1200px) {
  .main-content {
    flex-direction: column;
  }
  
  .sidebar {
    flex: none;
    width: 100%;
    padding: 16px;
  }

     .search-box {
     margin-bottom: 12px;
   }

  .data-card {
    padding: 20px;
  }

  .card-header {
    padding: 16px 20px;
  }

  .table-actions {
    flex-direction: column;
    gap: 12px;
  }

  .table-wrapper {
    overflow-x: auto;
  }

  .modern-table {
    min-width: 800px;
  }

  .pagination-wrapper {
    flex-direction: column;
    gap: 16px;
    padding: 16px 20px;
  }

  .pagination-info {
    text-align: center;
  }

  .form-grid {
    grid-template-columns: 1fr;
  }

  .modal-card {
    width: 95%;
    margin: 20px;
  }

  .modal-header {
    padding: 20px 24px;
  }

  .modal-body {
    padding: 24px;
  }
}
</style>