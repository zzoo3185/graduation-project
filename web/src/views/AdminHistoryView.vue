<template>
  <div class="history-view">
    <!-- 顶部导航栏 -->
    <div class="top-navbar">
      <div class="navbar-content">
        <div class="brand-section">
          <div class="brand-icon">📊</div>
          <div class="brand-text">
            <h1>预测历史</h1>
            <p>AI模型预测记录管理</p>
          </div>
        </div>

        <div class="navbar-actions">
          <div class="search-container">
            <div class="search-wrapper">
              <span class="search-icon">🔍</span>
              <input type="text" v-model="searchKeyword" placeholder="搜索记录..." class="search-input" @input="onSearch">
              <button v-if="searchKeyword" class="clear-search" @click="clearSearch">
                <span>✕</span>
              </button>
            </div>
          </div>

          <button class="nav-btn refresh-btn" @click="refreshData">
            <span class="btn-icon">🔄</span>
            <span class="btn-label">刷新</span>
          </button>
        </div>
      </div>
    </div>

    <!-- 统计卡片区域 -->
    <div class="stats-section">
      <div class="stat-card">
        <div class="stat-icon">📈</div>
        <div class="stat-content">
          <div class="stat-value">{{ totalCount }}</div>
          <div class="stat-label">总记录数</div>
        </div>
      </div>

      <div class="stat-card">
        <div class="stat-icon">🔍</div>
        <div class="stat-content">
          <div class="stat-value">{{ filteredAndSortedRecords.length }}</div>
          <div class="stat-label">筛选结果</div>
        </div>
      </div>

      <div v-if="searchKeyword" class="search-result-card">
        <div class="result-info">
          搜索 "<strong>{{ searchKeyword }}</strong>" 找到 <strong>{{ filteredAndSortedRecords.length }}</strong> 条记录
        </div>
        <button class="clear-result-btn" @click="clearSearch">清除</button>
      </div>
    </div>

    <!-- 数据卡片列表 -->
    <div class="records-container">
      <div v-for="(record, index) in filteredAndSortedRecords" :key="record.id" class="record-card">
        <div class="card-header">
          <div class="record-id">
            <span class="id-badge">#{{ record.id }}</span>
          </div>
          <div class="record-time">
            <span class="time-icon">🕒</span>
            <span class="time-text">{{ record.datatime }}</span>
          </div>
          <div class="card-actions">
            <button class="card-btn delete-btn" @click="deleteRecord(record.id)" :disabled="loading">
              <span class="btn-icon">🗑️</span>
            </button>
          </div>
        </div>

        <div class="card-body">
          <div class="input-section">
            <h4 class="section-title">
              <span class="title-icon">📝</span>
              输入内容
            </h4>
            <div class="content-box">
              <p class="content-text">{{ record.input }}</p>
            </div>
          </div>

          <div class="result-section">
            <h4 class="section-title">
              <span class="title-icon">🎯</span>
              预测结果
            </h4>
            <div class="result-box">
              <p class="result-text">{{ record.result }}</p>
            </div>
          </div>

          <div v-if="record.comment" class="comment-section">
            <h4 class="section-title">
              <span class="title-icon">💬</span>
              备注信息
            </h4>
            <div class="comment-box">
              <p class="comment-text">{{ record.comment }}</p>
            </div>
          </div>

          <div v-if="category !== 'algorithm' && (record.image || record.video)" class="media-section">
            <h4 class="section-title">
              <span class="title-icon">🎬</span>
              媒体文件
            </h4>
            <div class="media-grid">
              <div v-if="record.image" class="media-item image-item">
                <div class="media-preview" @click="viewImage(record.image)">
                  <img :src="record.image" alt="预览图片" class="media-img">
                  <div class="media-overlay">
                    <span class="overlay-icon">🔍</span>
                    <span class="overlay-text">查看图片</span>
                  </div>
                </div>
                <a :href="record.image" target="_blank" class="media-link">
                  <span class="link-icon">🔗</span>
                  原图链接
                </a>
              </div>

              <div v-if="record.video" class="media-item video-item">
                <video :src="record.video" class="media-video" controls preload="metadata"></video>
                <a :href="record.video" target="_blank" class="media-link">
                  <span class="link-icon">🔗</span>
                  原视频链接
                </a>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- 空状态 -->
    <div v-if="filteredAndSortedRecords.length === 0 && !loading" class="empty-state">
      <div class="empty-illustration">
        <div class="empty-icon">
          <span v-if="searchKeyword">🔍</span>
          <span v-else>📝</span>
        </div>
        <h3 class="empty-title">
          {{ searchKeyword ? '未找到匹配记录' : '暂无预测记录' }}
        </h3>
        <p class="empty-description">
          {{ searchKeyword ? `没有找到匹配 "${searchKeyword}" 的记录` : '还没有任何预测记录，开始使用AI模型进行预测吧！' }}
        </p>
        <button v-if="searchKeyword" class="empty-action-btn" @click="clearSearch">
          清除搜索条件
        </button>
      </div>
    </div>

    <!-- 加载状态 -->
    <div v-if="loading" class="loading-state">
      <div class="loading-animation">
        <div class="loading-spinner"></div>
        <div class="loading-text">
          <h3>正在加载数据...</h3>
          <p>请稍候片刻</p>
        </div>
      </div>
    </div>

    <!-- 底部分页 -->
    <div v-if="totalCount > 0" class="bottom-pagination">
      <div class="pagination-wrapper">
        <button class="page-btn prev-btn" @click="goToPage(currentPage - 1)" :disabled="!hasPrevious || loading">
          <span class="btn-icon">←</span>
          <span class="btn-text">上一页</span>
        </button>

        <div class="page-indicator">
          <div class="page-numbers">
            <span class="current-page">{{ currentPage }}</span>
            <span class="page-divider">/</span>
            <span class="total-pages">{{ totalPages }}</span>
          </div>
          <div class="page-details">
            共 {{ totalCount }} 条记录
          </div>
        </div>

        <button class="page-btn next-btn" @click="goToPage(currentPage + 1)" :disabled="!hasNext || loading">
          <span class="btn-text">下一页</span>
          <span class="btn-icon">→</span>
        </button>
      </div>
    </div>

    <!-- 图片预览模态框 -->
    <div v-if="imageModalVisible" class="image-modal" @click="closeImageModal">
      <div class="modal-backdrop"></div>
      <div class="modal-container" @click.stop>
        <div class="modal-header">
          <h4 class="modal-title">图片预览</h4>
          <button class="modal-close-btn" @click="closeImageModal">
            <span>✕</span>
          </button>
        </div>
        <div class="modal-content">
          <img :src="selectedImage" alt="图片预览" class="modal-image">
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue';
import http from '@/utils/http';

const category = "";

const records = ref([])
const loading = ref(false)
const currentPage = ref(1)
const totalCount = ref(0)
const nextUrl = ref(null)
const previousUrl = ref(null)
const imageModalVisible = ref(false)
const selectedImage = ref('')

// 排序相关状态
const sortField = ref('')
const sortOrder = ref('asc') // 'asc' 或 'desc'

// 搜索相关状态
const searchKeyword = ref('')

// 计算属性
const totalPages = computed(() => {
  return Math.ceil(totalCount.value / 10) // 假设每页10条
})

const hasNext = computed(() => {
  return nextUrl.value !== null
})

const hasPrevious = computed(() => {
  return previousUrl.value !== null
})

// 搜索过滤后的记录
const filteredRecords = computed(() => {
  if (!searchKeyword.value) {
    return records.value
  }

  const keyword = searchKeyword.value.toLowerCase()
  return records.value.filter(record => {
    const inputMatch = String(record.input || '').toLowerCase().includes(keyword)
    const resultMatch = String(record.result || '').toLowerCase().includes(keyword)
    const commentMatch = String(record.comment || '').toLowerCase().includes(keyword)
    return inputMatch || resultMatch || commentMatch
  })
})

// 排序并搜索后的记录
const filteredAndSortedRecords = computed(() => {
  const recordsToSort = filteredRecords.value

  if (!sortField.value) {
    return recordsToSort
  }

  const sorted = [...recordsToSort].sort((a, b) => {
    let aValue = a[sortField.value]
    let bValue = b[sortField.value]

    // 处理空值
    if (aValue === null || aValue === undefined) aValue = ''
    if (bValue === null || bValue === undefined) bValue = ''

    // 根据字段类型进行不同的处理
    if (sortField.value === 'id') {
      // ID字段按数字排序
      aValue = Number(aValue) || 0
      bValue = Number(bValue) || 0
    } else if (sortField.value === 'datatime') {
      // 时间字段转换为Date对象进行比较
      aValue = new Date(aValue)
      bValue = new Date(bValue)
    } else {
      // 其他字段（input, result, comment）转换为字符串进行比较
      aValue = String(aValue).toLowerCase()
      bValue = String(bValue).toLowerCase()
    }

    let comparison = 0
    if (aValue > bValue) {
      comparison = 1
    } else if (aValue < bValue) {
      comparison = -1
    }

    return sortOrder.value === 'asc' ? comparison : -comparison
  })

  return sorted
})

// 排序函数
const sortBy = (field) => {
  if (sortField.value === field) {
    // 如果点击的是当前排序字段，切换排序顺序
    sortOrder.value = sortOrder.value === 'asc' ? 'desc' : 'asc'
  } else {
    // 如果点击的是新字段，设置为该字段并默认升序
    sortField.value = field
    sortOrder.value = 'asc'
  }
}

// 搜索功能
const onSearch = () => {
  // 搜索是在本地数据中进行，不需要重新请求服务器
  console.log('搜索关键词:', searchKeyword.value)
}

const clearSearch = () => {
  searchKeyword.value = ''
  console.log('清除搜索')
}

// 获取数据
const fetchData = async (page = 1) => {
  loading.value = true
  try {
    const response = await http.get(`/api/history/history/?page=${page}`, {
      headers: {
        'accept': 'application/json'
      }
    })

    if (response.data) {
      totalCount.value = response.data.count
      nextUrl.value = response.data.next
      previousUrl.value = response.data.previous

      if (response.data.results && response.data.results.code === 0) {
        records.value = response.data.results.data
      } else {
        console.error('API返回错误:', response.data.results?.message)
        records.value = []
      }
    }
  } catch (error) {
    console.error('获取历史记录失败:', error)
    records.value = []
  } finally {
    loading.value = false
  }
}

// 刷新数据
const refreshData = () => {
  fetchData(currentPage.value)
}

// 删除记录
const deleteRecord = async (id) => {
  if (!confirm('确定要删除这条预测记录吗？')) {
    return
  }

  loading.value = true
  try {
    await http.delete(`/api/history/history/${id}/`, {
      headers: {
        'accept': 'application/json'
      }
    })

    // 删除成功后刷新数据
    await fetchData(currentPage.value)
    console.log('删除成功')
  } catch (error) {
    console.error('删除失败:', error)
    alert('删除失败，请重试')
  } finally {
    loading.value = false
  }
}

// 分页导航
const goToPage = (page) => {
  if (page >= 1 && page <= totalPages.value) {
    currentPage.value = page
    fetchData(page)
  }
}

// 图片预览功能
const viewImage = (imageUrl) => {
  selectedImage.value = imageUrl
  imageModalVisible.value = true
}

const closeImageModal = () => {
  imageModalVisible.value = false
  selectedImage.value = ''
}

onMounted(() => {
  fetchData()
})
</script>


<style scoped>
/* 主容器 */
.history-view {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  min-height: 100vh;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
  padding: 0;
}

/* 顶部导航栏 */
.top-navbar {
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(20px);
  border-bottom: 1px solid rgba(255, 255, 255, 0.2);
  padding: 20px 0;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
}

.navbar-content {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 24px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.brand-section {
  display: flex;
  align-items: center;
  gap: 16px;
}

.brand-icon {
  font-size: 32px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.brand-text h1 {
  margin: 0;
  font-size: 24px;
  font-weight: 700;
  color: #1a202c;
  letter-spacing: -0.5px;
}

.brand-text p {
  margin: 0;
  font-size: 14px;
  color: #718096;
  font-weight: 500;
}

.navbar-actions {
  display: flex;
  align-items: center;
  gap: 20px;
}

.search-container {
  position: relative;
}

.search-wrapper {
  display: flex;
  align-items: center;
  background: white;
  border: 2px solid #e2e8f0;
  border-radius: 12px;
  padding: 0;
  transition: all 0.3s ease;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.search-wrapper:focus-within {
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

.search-icon {
  padding: 12px 16px;
  color: #a0aec0;
  font-size: 16px;
}

.search-input {
  border: none;
  outline: none;
  padding: 12px 8px;
  font-size: 14px;
  color: #2d3748;
  background: transparent;
  width: 250px;
  font-weight: 500;
}

.search-input::placeholder {
  color: #a0aec0;
}

.clear-search {
  background: none;
  border: none;
  padding: 8px 12px;
  cursor: pointer;
  color: #a0aec0;
  font-size: 14px;
  border-radius: 8px;
  transition: all 0.2s ease;
}

.clear-search:hover {
  background: #f7fafc;
  color: #2d3748;
}

.nav-btn {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 12px 20px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  border-radius: 10px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 600;
  transition: all 0.3s ease;
  box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3);
}

.nav-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(102, 126, 234, 0.4);
}

.btn-icon {
  font-size: 16px;
}

/* 统计卡片区域 */
.stats-section {
  max-width: 1200px;
  margin: 0 auto;
  padding: 32px 24px;
  display: flex;
  gap: 24px;
  flex-wrap: wrap;
}

.stat-card {
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(20px);
  border-radius: 16px;
  padding: 24px;
  display: flex;
  align-items: center;
  gap: 16px;
  min-width: 200px;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.2);
  transition: all 0.3s ease;
}

.stat-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 12px 40px rgba(0, 0, 0, 0.15);
}

.stat-icon {
  font-size: 32px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.stat-content {
  flex: 1;
}

.stat-value {
  font-size: 32px;
  font-weight: 800;
  color: #1a202c;
  line-height: 1;
  margin-bottom: 4px;
}

.stat-label {
  font-size: 14px;
  color: #718096;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.search-result-card {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border-radius: 16px;
  padding: 20px 24px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  flex: 1;
  min-width: 300px;
  box-shadow: 0 8px 32px rgba(102, 126, 234, 0.3);
}

.result-info {
  font-size: 14px;
  font-weight: 500;
}

.clear-result-btn {
  background: rgba(255, 255, 255, 0.2);
  border: 1px solid rgba(255, 255, 255, 0.3);
  color: white;
  padding: 8px 16px;
  border-radius: 8px;
  cursor: pointer;
  font-size: 12px;
  font-weight: 600;
  transition: all 0.2s ease;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.clear-result-btn:hover {
  background: rgba(255, 255, 255, 0.3);
  transform: translateY(-1px);
}

/* 数据卡片容器 */
.records-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 24px 32px;
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.record-card {
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(20px);
  border-radius: 20px;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.2);
  overflow: hidden;
  transition: all 0.3s ease;
}

.record-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 16px 48px rgba(0, 0, 0, 0.15);
}

.card-header {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 20px 24px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  color: white;
}

.record-id .id-badge {
  background: rgba(255, 255, 255, 0.2);
  border: 1px solid rgba(255, 255, 255, 0.3);
  color: white;
  padding: 8px 16px;
  border-radius: 12px;
  font-size: 14px;
  font-weight: 700;
  backdrop-filter: blur(10px);
}

.record-time {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 14px;
  font-weight: 500;
  opacity: 0.9;
}

.time-icon {
  font-size: 16px;
}

.card-actions {
  display: flex;
  gap: 8px;
}

.card-btn {
  background: rgba(255, 255, 255, 0.2);
  border: 1px solid rgba(255, 255, 255, 0.3);
  color: white;
  padding: 8px 12px;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.2s ease;
  backdrop-filter: blur(10px);
}

.card-btn:hover {
  background: rgba(255, 255, 255, 0.3);
  transform: scale(1.05);
}

.card-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.card-body {
  padding: 24px;
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.section-title {
  display: flex;
  align-items: center;
  gap: 8px;
  margin: 0 0 12px 0;
  font-size: 16px;
  font-weight: 700;
  color: #2d3748;
}

.title-icon {
  font-size: 18px;
}

.content-box, .result-box, .comment-box {
  background: #f7fafc;
  border: 2px solid #e2e8f0;
  border-radius: 12px;
  padding: 16px 20px;
}

.content-text, .comment-text {
  margin: 0;
  color: #4a5568;
  font-size: 14px;
  line-height: 1.6;
}

.result-text {
  margin: 0;
  color: #2d3748;
  font-size: 14px;
  font-weight: 600;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  line-height: 1.6;
}

.comment-text {
  font-style: italic;
  opacity: 0.8;
}

.media-section {
  border-top: 1px solid #e2e8f0;
  padding-top: 20px;
}

.media-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 16px;
}

.media-item {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.media-preview {
  position: relative;
  border-radius: 12px;
  overflow: hidden;
  cursor: pointer;
  aspect-ratio: 16/9;
  background: #f7fafc;
}

.media-img, .media-video {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.3s ease;
}

.media-preview:hover .media-img {
  transform: scale(1.05);
}

.media-overlay {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.7);
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 8px;
  opacity: 0;
  transition: opacity 0.3s ease;
  color: white;
}

.media-preview:hover .media-overlay {
  opacity: 1;
}

.overlay-icon {
  font-size: 24px;
}

.overlay-text {
  font-size: 12px;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.media-link {
  display: flex;
  align-items: center;
  gap: 6px;
  color: #667eea;
  text-decoration: none;
  font-size: 12px;
  font-weight: 600;
  padding: 8px 12px;
  background: #edf2f7;
  border-radius: 8px;
  transition: all 0.2s ease;
}

.media-link:hover {
  background: #e2e8f0;
  transform: translateY(-1px);
}

.link-icon {
  font-size: 14px;
}

/* 空状态 */
.empty-state {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 24px 32px;
}

.empty-illustration {
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(20px);
  border-radius: 20px;
  padding: 80px 40px;
  text-align: center;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.2);
}

.empty-icon {
  font-size: 80px;
  margin-bottom: 32px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.empty-title {
  margin: 0 0 16px 0;
  font-size: 28px;
  color: #2d3748;
  font-weight: 700;
}

.empty-description {
  margin: 0 0 32px 0;
  color: #718096;
  font-size: 16px;
  line-height: 1.6;
  max-width: 500px;
  margin-left: auto;
  margin-right: auto;
}

.empty-action-btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  padding: 16px 32px;
  border-radius: 12px;
  font-size: 16px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 8px 20px rgba(102, 126, 234, 0.3);
}

.empty-action-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 12px 28px rgba(102, 126, 234, 0.4);
}

/* 加载状态 */
.loading-state {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 24px 32px;
}

.loading-animation {
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(20px);
  border-radius: 20px;
  padding: 80px 40px;
  text-align: center;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.2);
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 24px;
}

.loading-spinner {
  width: 60px;
  height: 60px;
  border: 4px solid rgba(102, 126, 234, 0.2);
  border-top: 4px solid #667eea;
  border-radius: 50%;
  animation: spin 1s linear infinite;
}

@keyframes spin {
  0% { transform: rotate(0deg); }
  100% { transform: rotate(360deg); }
}

.loading-text h3 {
  margin: 0 0 8px 0;
  font-size: 24px;
  color: #2d3748;
  font-weight: 700;
}

.loading-text p {
  margin: 0;
  color: #718096;
  font-size: 16px;
}

/* 分页样式 */
.bottom-pagination {
  max-width: 1200px;
  margin: 0 auto;
  padding: 32px 24px;
}

.pagination-wrapper {
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(20px);
  border-radius: 16px;
  padding: 24px 32px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.2);
  gap: 24px;
}

.page-btn {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 12px 20px;
  background: white;
  border: 2px solid #e2e8f0;
  border-radius: 10px;
  cursor: pointer;
  font-size: 14px;
  font-weight: 600;
  color: #4a5568;
  transition: all 0.3s ease;
  text-decoration: none;
}

.page-btn:hover:not(:disabled) {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border-color: #667eea;
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(102, 126, 234, 0.3);
}

.page-btn:disabled {
  background: #f8fafc;
  color: #cbd5e0;
  border-color: #e2e8f0;
  cursor: not-allowed;
}

.page-indicator {
  text-align: center;
}

.page-numbers {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 4px;
}

.current-page {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 8px 16px;
  border-radius: 8px;
  font-weight: 700;
  font-size: 16px;
}

.page-divider {
  color: #a0aec0;
  font-size: 18px;
  font-weight: 300;
}

.total-pages {
  color: #718096;
  font-size: 16px;
  font-weight: 600;
}

.page-details {
  color: #a0aec0;
  font-size: 14px;
  font-weight: 500;
}

/* 图片预览模态框 */
.image-modal {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
  backdrop-filter: blur(10px);
}

.modal-backdrop {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.8);
  animation: fadeIn 0.3s ease;
}

.modal-container {
  position: relative;
  max-width: 90vw;
  max-height: 90vh;
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(20px);
  border-radius: 20px;
  overflow: hidden;
  box-shadow: 0 25px 50px rgba(0, 0, 0, 0.25);
  border: 1px solid rgba(255, 255, 255, 0.2);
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
    transform: scale(0.9) translateY(30px);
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
  padding: 24px 32px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
}

.modal-title {
  margin: 0;
  font-size: 20px;
  font-weight: 700;
}

.modal-close-btn {
  background: rgba(255, 255, 255, 0.2);
  border: 2px solid rgba(255, 255, 255, 0.3);
  color: white;
  width: 44px;
  height: 44px;
  border-radius: 50%;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 20px;
  font-weight: 600;
  transition: all 0.3s ease;
  backdrop-filter: blur(10px);
}

.modal-close-btn:hover {
  background: rgba(255, 255, 255, 0.3);
  border-color: rgba(255, 255, 255, 0.5);
  transform: scale(1.1);
}

.modal-content {
  padding: 0;
  display: flex;
  justify-content: center;
  align-items: center;
  max-height: calc(90vh - 100px);
}

.modal-image {
  max-width: 100%;
  max-height: 100%;
  object-fit: contain;
  display: block;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .navbar-content {
    flex-direction: column;
    gap: 16px;
    align-items: stretch;
  }

  .navbar-actions {
    flex-direction: column;
    gap: 12px;
  }

  .search-input {
    width: 100%;
  }

  .stats-section {
    padding: 24px 16px;
    flex-direction: column;
  }

  .stat-card {
    min-width: auto;
  }

  .records-container {
    padding: 0 16px 24px;
  }

  .card-header {
    flex-direction: column;
    gap: 12px;
    align-items: flex-start;
  }

  .card-body {
    padding: 20px;
    gap: 16px;
  }

  .media-grid {
    grid-template-columns: 1fr;
  }

  .pagination-wrapper {
    flex-direction: column;
    gap: 16px;
    padding: 20px 24px;
  }

  .page-numbers {
    justify-content: center;
  }

  .bottom-pagination {
    padding: 24px 16px;
  }

  .empty-illustration {
    padding: 60px 24px;
  }

  .loading-animation {
    padding: 60px 24px;
  }

  .modal-container {
    max-width: 95vw;
    max-height: 95vh;
    margin: 20px;
  }

  .modal-header {
    padding: 20px 24px;
  }

  .modal-title {
    font-size: 18px;
  }
}

@media (max-width: 480px) {
  .brand-text h1 {
    font-size: 20px;
  }

  .brand-text p {
    font-size: 12px;
  }

  .stat-card {
    padding: 20px;
  }

  .stat-icon {
    font-size: 28px;
  }

  .stat-value {
    font-size: 28px;
  }

  .section-title {
    font-size: 14px;
  }

  .empty-icon {
    font-size: 60px;
  }

  .empty-title {
    font-size: 24px;
  }

  .empty-description {
    font-size: 14px;
  }
}
</style>