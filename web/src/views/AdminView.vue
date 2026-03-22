<template>
    <div class="admin-layout">
      <header class="admin-header">
        <div class="admin-title">
          <h1>{{ topic }}管理系统</h1>
        </div>
        <div class="admin-user">
          <span>管理员：{{ userStore.username }}</span>
          <button class="back-btn" @click="goBack">返回首页</button>
          <button class="logout-btn" @click="handleLogout">退出</button>
        </div>
      </header>
  
      <div class="admin-container">
        <nav class="admin-sidebar">
          <div class="nav3d-container" @mousemove="handleMouseMove">
            <div class="nav3d" ref="nav3d">
              <div v-for="(item, index) in adminMenuItems" :key="item.key" 
                   :class="['nav-item-3d', { active: currentTab === item.key }]"
                   :style="getNavItemStyle(index, adminMenuItems.length)"
                   @click="currentTab = item.key">
                <span class="nav-icon-3d">{{ item.icon }}</span>
                <span class="nav-text-3d">{{ item.title }}</span>
              </div>
            </div>
          </div>
          
          <!-- 传统菜单备选 -->
          <div class="traditional-menu">
            <h3 class="menu-title">快速导航</h3>
            <ul class="menu-list">
              <li v-for="item in adminMenuItems" :key="'trad-' + item.key" 
                  :class="{ active: currentTab === item.key }"
                  @click="currentTab = item.key">
                <span class="menu-icon">{{ item.icon }}</span>
                <span class="menu-text">{{ item.title }}</span>
              </li>
            </ul>
          </div>
        </nav>
  
        <main class="admin-content">
          <div class="content-header">
            <h2>{{ getCurrentTabTitle() }}</h2>
          </div>
  
          <div class="content-body">
            <component :is="currentComponent" v-if="currentComponent" />
          </div>
        </main>
      </div>
    </div>
</template>
  
<script setup>
  import { ref, computed, onMounted, watch, markRaw } from 'vue'
  import { useRouter } from 'vue-router'
  import { useUserStore } from '@/stores/userStore'
  
  // 使用Vite的glob导入功能预加载所有Admin组件
  const adminComponents = import.meta.glob('@/views/Admin*View.vue', { eager: false });
  
  // 存储已加载的组件
  const loadedComponents = ref({});
  
  const router = useRouter();
  const userStore = useUserStore();
  
  const currentTab = ref('');
  
  const topic = 'AI文本内容检测系统设计与实现';
  
  const menu = [
  { title: 'users', description: '角色管理', icon: '👥' },
  { title: 'dataset', description: '数据集管理', icon: '🗂️' },
  { title: 'history', description: '模型预测', icon: '📈' }
];
  
  const functions = [
  ];
  
  const page = [
];
  
  // 新增：3D导航相关
  const nav3d = ref(null);
  const currentAngle = ref(0);
  
  // 新增：处理鼠标移动
  const handleMouseMove = (e) => {
    if (!nav3d.value) return;
    const rect = e.currentTarget.getBoundingClientRect();
    const x = (e.clientX - rect.left) / rect.width - 0.5;
    currentAngle.value = x * 360;
    nav3d.value.style.transform = `rotateY(${currentAngle.value}deg)`;
  };
  
  // 新增：获取导航项样式
  const getNavItemStyle = (index, total) => {
    const angle = (360 / total) * index;
    return {
      transform: `rotateY(${angle}deg) translateZ(120px)`
    };
  };
  
  // 合并所有菜单项
  const menuItems = computed(() => {
    const allItems = [...menu, ...functions, ...page];
    // 根据用户权限过滤菜单项
    return allItems
      .filter(item => userStore.userPermissions.includes(item.title))
      .map(item => ({
        key: item.title,
        title: item.description,
        icon: item.icon,
        component: getComponentName(item.title)
      }));
  });
  
// 别名保持兼容性
const adminMenuItems = computed(() => menuItems.value);

// 将下划线命名转换为驼峰命名
const toCamelCase = (text) => {
  if (!text) return "";
  return text.split('_').map(word => word.charAt(0).toUpperCase() + word.slice(1)).join('');
};

// 根据title生成组件路径键
const generateComponentKey = (title) => {
  // 处理下划线命名，转换为驼峰命名
  const camelCaseTitle = toCamelCase(title);
  const componentName = 'Admin' + camelCaseTitle + 'View';
  return `/src/views/${componentName}.vue`;
};

// 动态加载组件
const loadComponent = async (componentName) => {
  try {
    const componentKey = generateComponentKey(componentName);
    
    // 处理下划线命名，转换为驼峰命名
    const camelCaseTitle = toCamelCase(componentName);

    // 尝试多种可能的路径格式
    const possibleKeys = [
      componentKey,
      `@/views/Admin${camelCaseTitle}View.vue`,
      `/src/views/Admin${camelCaseTitle}View.vue`
    ];

    for (const key of possibleKeys) {
      if (adminComponents[key]) {
        const module = await adminComponents[key]();
        loadedComponents.value[componentName] = markRaw(module.default);
        return module.default;
      }
    }

    console.error(`未找到组件: ${componentName}`);
    return null;
  } catch (error) {
    console.error(`加载组件失败 ${componentName}:`, error);
    return null;
  }
};

// 根据菜单项标题获取对应的组件名称
const getComponentName = (title) => {
  // 处理下划线命名，转换为驼峰命名
  const camelCaseTitle = toCamelCase(title);
  // 动态生成组件名：Admin + 驼峰命名 + View
  return 'Admin' + camelCaseTitle + 'View'
}
  
  // 获取当前选中项对应的组件
  const currentComponent = computed(() => {
    return loadedComponents.value[currentTab.value];
  });
  
  // 监听currentTab变化，动态加载组件
  watch(currentTab, async (newValue, oldValue) => {
    if (newValue && !loadedComponents.value[newValue]) {
      const component = await loadComponent(newValue);
      if (component) {
        // 强制触发响应式更新
        loadedComponents.value = { ...loadedComponents.value };
      }
    }
  });
  
  // 初始化管理页面
  onMounted(async () => {
    // 确保用户有基本权限访问管理页面
    if (userStore.userPermissions.length === 0) {
      // 设置管理员默认权限
      userStore.setUserPermissions(['users', 'dataset']);
    }
  
    // 设置默认选中为菜单列表的第一个项目
    if (menuItems.value.length > 0) {
      currentTab.value = menuItems.value[0].key
      // 加载默认组件
      await loadComponent(currentTab.value);
      // 强制触发响应式更新
      loadedComponents.value = { ...loadedComponents.value };
    }
  })
  
  const getCurrentTabTitle = () => {
    const item = menuItems.value.find(item => item.key === currentTab.value)
    return item ? item.title : '管理面板'
  }
  
  const goBack = () => {
    router.push('/')
  }
  
  const handleLogout = () => {
    userStore.logout()
    router.push('/login')
  }
</script>

<style scoped>

.admin-layout {
  height: 100vh;
  display: flex;
  flex-direction: column;
  background: linear-gradient(135deg, #e0f2fe 0%, #b3e5fc 50%, #81d4fa 100%);
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
}

.admin-header {
  height: 70px;
  background: linear-gradient(45deg, rgba(224, 242, 254, 0.9), rgba(186, 230, 253, 0.9), rgba(224, 242, 254, 0.9));
  color: #0c4a6e;
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0 20px;
  box-shadow: 0 4px 20px rgba(14, 116, 144, 0.1);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid rgba(14, 116, 144, 0.2);
  z-index: 100;
}

.admin-title h1 {
  margin: 0;
  font-size: 1.2rem;
  font-weight: bold;
  color: #0c4a6e;
  cursor: pointer;
  transition: all 0.3s ease;
  text-shadow: 0 2px 4px rgba(14, 116, 144, 0.2);
}

.admin-title h1:hover {
  transform: translateY(-2px);
  color: #0284c7;
  text-shadow: 0 4px 8px rgba(2, 132, 199, 0.4);
}

.admin-user {
  display: flex;
  align-items: center;
  gap: 15px;
  font-size: 14px;
  color: rgba(12, 74, 110, 0.8);
}

.back-btn {
  background: linear-gradient(45deg, #0ea5e9, #06b6d4);
  color: white;
  border: none;
  padding: 8px 15px;
  border-radius: 20px;
  cursor: pointer;
  font-size: 14px;
  transition: all 0.3s;
  box-shadow: 0 4px 15px rgba(14, 165, 233, 0.3);
}

.back-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(14, 165, 233, 0.4);
}

.logout-btn {
  background: linear-gradient(45deg, #f87171, #fb7185);
  color: white;
  border: none;
  padding: 8px 15px;
  border-radius: 20px;
  cursor: pointer;
  font-size: 14px;
  transition: all 0.3s;
  box-shadow: 0 4px 15px rgba(248, 113, 113, 0.3);
}

.logout-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(248, 113, 113, 0.4);
}

.admin-container {
  flex: 1;
  display: flex;
  overflow: hidden;
}

.admin-sidebar {
  width: 320px;
  background: rgba(224, 242, 254, 0.9);
  backdrop-filter: blur(20px);
  border-right: 1px solid rgba(14, 116, 144, 0.2);
  box-shadow: 4px 0 20px rgba(14, 116, 144, 0.1);
  z-index: 50;
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

/* 3D导航容器 */
.nav3d-container {
  height: 350px;
  display: flex;
  justify-content: center;
  align-items: center;
  perspective: 1000px;
  background: radial-gradient(circle at center, rgba(14, 165, 233, 0.15) 0%, transparent 70%);
  border-bottom: 2px solid rgba(14, 116, 144, 0.3);
  margin: 20px;
  border-radius: 20px;
  position: relative;
  overflow: hidden;
}

.nav3d-container::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: 
    radial-gradient(circle at 30% 40%, rgba(14, 165, 233, 0.12) 0%, transparent 50%),
    radial-gradient(circle at 70% 60%, rgba(6, 182, 212, 0.12) 0%, transparent 50%);
  pointer-events: none;
}

.nav3d {
  width: 250px;
  height: 250px;
  position: relative;
  transform-style: preserve-3d;
  transition: transform 0.5s cubic-bezier(0.25, 0.46, 0.45, 0.94);
}

.nav-item-3d {
  position: absolute;
  width: 70px;
  height: 70px;
  background: linear-gradient(135deg, #0ea5e9, #0284c7);
  color: white;
  border-radius: 12px;
  cursor: pointer;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  top: 50%;
  left: 50%;
  margin-left: -35px;
  margin-top: -35px;
  transition: all 0.3s ease;
  box-shadow: 
    0 8px 32px rgba(14, 165, 233, 0.3),
    inset 0 1px 0 rgba(255, 255, 255, 0.2);
  border: 1px solid rgba(255, 255, 255, 0.2);
  transform-origin: center center -120px;
}

.nav-item-3d:hover {
  background: linear-gradient(135deg, #0284c7, #0369a1);
  transform: scale(1.1);
  box-shadow: 
    0 12px 48px rgba(14, 165, 233, 0.5),
    inset 0 1px 0 rgba(255, 255, 255, 0.3);
}

.nav-item-3d.active {
  background: linear-gradient(135deg, #06b6d4, #0891b2);
  box-shadow: 
    0 12px 48px rgba(6, 182, 212, 0.6),
    inset 0 1px 0 rgba(255, 255, 255, 0.3);
  transform: scale(1.15);
}

.nav-item-3d.active:hover {
  background: linear-gradient(135deg, #0891b2, #0e7490);
}

.nav-icon-3d {
  font-size: 20px;
  margin-bottom: 4px;
  filter: drop-shadow(0 2px 4px rgba(0, 0, 0, 0.3));
}

.nav-text-3d {
  font-size: 10px;
  font-weight: 600;
  text-align: center;
  line-height: 1;
  text-shadow: 0 1px 2px rgba(0, 0, 0, 0.3);
}

/* 传统菜单 */
.traditional-menu {
  flex: 1;
  padding: 20px;
  overflow-y: auto;
}

.menu-title {
  margin: 0 0 16px 0;
  font-size: 14px;
  font-weight: 600;
  color: rgba(12, 74, 110, 0.8);
  text-transform: uppercase;
  letter-spacing: 0.5px;
  padding-bottom: 8px;
  border-bottom: 1px solid rgba(14, 116, 144, 0.3);
}

.menu-list {
  list-style: none;
  padding: 0;
  margin: 0;
}

.menu-list li {
  padding: 12px 16px;
  cursor: pointer;
  transition: all 0.3s ease;
  border-radius: 8px;
  margin-bottom: 4px;
  display: flex;
  align-items: center;
  gap: 12px;
  font-size: 13px;
  color: rgba(12, 74, 110, 0.7);
}

.menu-list li:hover:not(.active) {
  background: rgba(14, 165, 233, 0.15);
  color: #0c4a6e;
  transform: translateX(4px);
}

.menu-list li.active {
  background: linear-gradient(90deg, rgba(14, 165, 233, 0.25), rgba(6, 182, 212, 0.15));
  color: #0284c7;
  border-left: 3px solid #0284c7;
  font-weight: 500;
}

.menu-icon {
  font-size: 16px;
  width: 20px;
  text-align: center;
  filter: drop-shadow(0 1px 2px rgba(0, 0, 0, 0.3));
}

.menu-text {
  flex: 1;
}

.admin-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  background: rgba(240, 249, 255, 0.8);
  backdrop-filter: blur(10px);
}

.content-header {
  height: 60px;
  background: rgba(224, 242, 254, 0.9);
  backdrop-filter: blur(15px);
  border-bottom: 1px solid rgba(14, 116, 144, 0.2);
  display: flex;
  align-items: center;
  padding: 0 24px;
  box-shadow: 0 4px 20px rgba(14, 116, 144, 0.08);
}

.content-header h2 {
  margin: 0;
  font-size: 18px;
  color: #0c4a6e;
  font-weight: 600;
  text-shadow: 0 2px 4px rgba(14, 116, 144, 0.2);
}

.content-body {
  flex: 1;
  padding: 24px;
  overflow-y: auto;
  background: rgba(240, 249, 255, 0.5);
  position: relative;
}

.content-body::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: 
    radial-gradient(circle at 20% 80%, rgba(14, 165, 233, 0.05) 0%, transparent 50%),
    radial-gradient(circle at 80% 20%, rgba(6, 182, 212, 0.05) 0%, transparent 50%);
  pointer-events: none;
}

/* 滚动条样式 */
.traditional-menu::-webkit-scrollbar,
.content-body::-webkit-scrollbar {
  width: 6px;
}

.traditional-menu::-webkit-scrollbar-track,
.content-body::-webkit-scrollbar-track {
  background: rgba(14, 116, 144, 0.1);
  border-radius: 3px;
}

.traditional-menu::-webkit-scrollbar-thumb,
.content-body::-webkit-scrollbar-thumb {
  background: rgba(14, 165, 233, 0.3);
  border-radius: 3px;
  transition: background 0.3s ease;
}

.traditional-menu::-webkit-scrollbar-thumb:hover,
.content-body::-webkit-scrollbar-thumb:hover {
  background: rgba(14, 165, 233, 0.5);
}

/* 响应式设计 */
@media (max-width: 968px) {
  .admin-sidebar {
    width: 280px;
  }
  
  .nav3d-container {
    height: 300px;
  }
  
  .nav3d {
    width: 200px;
    height: 200px;
  }
  
  .nav-item-3d {
    width: 60px;
    height: 60px;
    margin-left: -30px;
    margin-top: -30px;
  }
}

@media (max-width: 768px) {
  .admin-sidebar {
    width: 240px;
  }

  .nav3d-container {
    height: 250px;
    margin: 15px;
  }

  .nav3d {
    width: 180px;
    height: 180px;
  }

  .nav-item-3d {
    width: 50px;
    height: 50px;
    margin-left: -25px;
    margin-top: -25px;
  }

  .nav-icon-3d {
    font-size: 16px;
  }

  .nav-text-3d {
    font-size: 9px;
  }

  .content-body {
    padding: 16px;
  }

  .admin-user {
    gap: 10px;
  }

  .admin-user span {
    display: none;
  }
}

@media (max-width: 576px) {
  .admin-container {
    flex-direction: column;
  }

  .admin-sidebar {
    width: 100%;
    height: 200px;
    border-right: none;
    border-bottom: 1px solid rgba(14, 116, 144, 0.2);
    flex-direction: row;
  }

  .nav3d-container {
    width: 200px;
    height: 160px;
    margin: 10px;
    flex-shrink: 0;
  }

  .nav3d {
    width: 150px;
    height: 150px;
  }

  .traditional-menu {
    flex: 1;
    padding: 10px;
  }

  .menu-list {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
  }

  .menu-list li {
    flex: 1;
    min-width: 80px;
    padding: 8px;
    font-size: 11px;
    justify-content: center;
    text-align: center;
  }

  .menu-icon {
    margin-bottom: 2px;
  }

  .menu-text {
    flex: none;
  }
}

</style>