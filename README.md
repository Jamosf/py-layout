# Django REST Framework 模板项目

这是一个基于 Django 和 Django REST Framework (DRF) 构建的模板项目，用于快速开发 RESTful API 服务。

## 项目结构

```
xxx-server/
├── src/                    # 项目源代码目录
│   ├── manage.py          # Django 管理命令入口
│   ├── server/            # 项目配置目录
│   │   ├── __init__.py
│   │   ├── settings.py    # 项目配置文件
│   │   ├── settings_local.py  # 本地配置文件
│   │   ├── urls.py        # 项目根 URL 配置
│   │   ├── wsgi.py        # WSGI 配置
│   │   └── asgi.py        # ASGI 配置
│   └── myapp/             # 示例应用目录
│       ├── __init__.py
│       ├── admin.py       # Django Admin 配置
│       ├── apps.py        # 应用配置
│       ├── models.py      # 数据模型定义
│       ├── views.py       # 视图逻辑
│       ├── serializers.py # 序列化器
│       ├── urls.py        # 应用 URL 配置
│       ├── tests.py       # 单元测试
│       └── migrations/    # 数据库迁移文件
├── docker/                 # Docker相关文件
│   ├── Dockerfile         # Docker镜像构建文件
│   ├── docker-compose.yml # Docker Compose编排文件
│   ├── nginx.conf         # Nginx配置文件
│   └── .dockerignore      # Docker忽略文件
├── chart/                  # Helm Chart部署文件
│   └── xxx-server/        # Helm Chart
│       ├── Chart.yaml     # Chart定义文件
│       ├── values.yaml    # 默认配置值
│       └── templates/     # 模板文件
├── requirements.txt        # 项目依赖
└── README.md              # 项目说明文档
```

## 各组件说明

### 项目配置 (server/)

- [settings.py](file:///Users/sr.feng/workspace/xxx-server/src/server/settings.py): 项目的核心配置文件，包括数据库配置、中间件、已安装的应用等
- [settings_local.py](file:///Users/sr.feng/workspace/xxx-server/src/server/settings_local.py): 本地配置文件，包含敏感信息和环境特定配置
- [urls.py](file:///Users/sr.feng/workspace/xxx-server/src/server/urls.py): 项目的根 URL 配置，负责将请求路由到不同的应用
- [wsgi.py](file:///Users/sr.feng/workspace/xxx-server/src/server/wsgi.py): WSGI 入口文件，用于生产环境部署
- [asgi.py](file:///Users/sr.feng/workspace/xxx-server/src/server/asgi.py): ASGI 入口文件，支持异步请求处理

### 示例应用 (myapp/)

这是一个完整的 RESTful API 应用示例，包含以下组件：

#### 核心组件

- [models.py](file:///Users/sr.feng/workspace/xxx-server/src/myapp/models.py): 定义了两个数据模型：
  - `Category`: 商品分类模型
  - `Product`: 商品模型，与 Category 是外键关系

- [serializers.py](file:///Users/sr.feng/workspace/xxx-server/src/myapp/serializers.py): 定义了模型的序列化器，用于将模型实例转换为 JSON 格式以及反向转换：
  - `CategorySerializer`: Category 模型的序列化器
  - `ProductSerializer`: Product 模型的序列化器
  - `ProductCreateSerializer`: 专门用于创建 Product 的序列化器

- [views.py](file:///Users/sr.feng/workspace/xxx-server/src/myapp/views.py): 实现了基于 ViewSet 的视图逻辑：
  - `CategoryViewSet`: Category 模型的视图集，支持完整的 CRUD 操作
  - `ProductViewSet`: Product 模型的视图集，支持完整的 CRUD 操作
  - 两个视图集都支持过滤、搜索和排序功能

- [urls.py](file:///Users/sr.feng/workspace/xxx-server/src/myapp/urls.py): 使用 DRF 的路由器自动配置 URL 路由

#### 辅助组件

- [admin.py](file:///Users/sr.feng/workspace/xxx-server/src/myapp/admin.py): 将模型注册到 Django Admin 后台管理界面
- [apps.py](file:///Users/sr.feng/workspace/xxx-server/src/myapp/apps.py): 应用配置文件
- [tests.py](file:///Users/sr.feng/workspace/xxx-server/src/myapp/tests.py): 包含模型测试和 API 测试
- [migrations/](file:///Users/sr.feng/workspace/xxx-server/src/myapp/migrations): 数据库迁移文件目录

## 配置管理

本项目支持本地配置文件，以适应不同环境的需求：

1. 复制示例配置文件：
   ```bash
   cd src/server
   cp settings_local.py settings_local.py
   ```

2. 根据需要修改 [settings_local.py](file:///Users/sr.feng/workspace/xxx-server/src/server/settings_local.py) 中的配置，例如数据库连接、密钥等

注意：[settings_local.py](file:///Users/sr.feng/workspace/xxx-server/src/server/settings_local.py) 文件不会被提交到版本控制系统中，确保敏感信息安全。

## 日志配置

项目包含默认的日志配置，可以根据环境进行调整：

- 在开发环境中，日志会输出到控制台和文件中
- 在生产环境中，可以根据需要调整日志级别和输出方式
- 日志文件默认存储在 `logs/django.log` 文件中
- 可以在 [settings_local.py](file:///Users/sr.feng/workspace/xxx-server/src/server/settings_local.py) 中覆盖默认的日志配置

## Docker部署

项目包含Docker支持，可以使用Docker容器化部署：

1. 构建Docker镜像：
   ```bash
   docker build -t xxx-server -f docker/Dockerfile .
   ```

2. 运行容器：
   ```bash
   docker run -p 8000:8000 xxx-server
   ```

3. 或使用docker-compose（需要创建docker-compose.yml文件）：
   ```bash
   docker-compose up --build
   ```

## Helm Chart部署

项目支持使用Helm Chart在Kubernetes集群中部署：

1. 构建Docker镜像并推送到镜像仓库：
   ```bash
   docker build -t xxx-server -f docker/Dockerfile .
   docker tag xxx-server:latest your-registry/xxx-server:latest
   docker push your-registry/xxx-server:latest
   ```

2. 修改 [chart/xxx-server/values.yaml](file:///Users/sr.feng/workspace/xxx-server/chart/xxx-server/values.yaml) 中的配置值，如镜像地址等

3. 数据库配置应通过 [settings_local.py](file:///Users/sr.feng/workspace/xxx-server/src/server/settings_local.py) 文件进行管理，而不是在 Helm Chart 中配置。在部署时，可以通过 Kubernetes Secret 或 ConfigMap 将数据库配置挂载到容器中：

   ```bash
   # 创建包含数据库配置的 Secret
   kubectl create secret generic db-config \
     --from-literal=DATABASE_URL=mysql://user:password@db-host:3306/dbname
   
   # 在部署时引用该 Secret
   helm install xxx-server ./chart/xxx-server \
     --set django.settingsModule=server.settings_local
   ```

4. 使用Helm部署到Kubernetes集群：
   ```bash
   helm install xxx-server ./chart/xxx-server
   ```

### 关于Nginx在集群中的使用

在集群部署环境中，当使用Ingress Controller时，通常不需要在应用Pod中包含Nginx sidecar容器：

1. **使用Ingress Controller**（推荐）：
   - Kubernetes Ingress Controller（如Nginx Ingress Controller）处理外部流量路由、SSL终止和负载均衡
   - 应用容器直接通过Service暴露端口，无需Nginx sidecar
   - 静态文件可以由CDN或对象存储提供，或通过Ingress直接路由到应用

2. **应用内嵌Nginx**：
   - 仅在特殊需求下使用，例如需要在应用层面处理复杂的静态文件服务或特殊路由逻辑
   - 当前的Helm Chart支持通过设置 `nginx.enabled=true` 启用Nginx sidecar
   - 默认情况下，Nginx sidecar是禁用的

你可以根据实际需求选择合适的方案。

## 运行项目

### 本地开发环境

1. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```

2. 设置环境变量：
   ```bash
   export PYTHONPATH=/path/to/project/src
   export DJANGO_SETTINGS_MODULE=server.settings
   ```

3. 复制并配置本地设置（可选）：
   ```bash
   cd src/server
   cp settings_local.py settings_local.py
   # 修改 settings_local.py 中的配置，包括数据库连接等
   ```

4. 运行数据库迁移：
   ```bash
   cd src
   python manage.py migrate
   ```

5. 启动开发服务器：
   ```bash
   python manage.py runserver
   ```

## API 端点

启动服务器后，可以通过以下 URL 访问 API：

- Admin 界面: http://127.0.0.1:8000/admin/
- API 根路径: http://127.0.0.1:8000/myapp/api/
- Categories API: http://127.0.0.1:8000/myapp/api/categories/
- Products API: http://127.0.0.1:8000/myapp/api/products/

## 测试

运行测试：
```bash
python manage.py test myapp
```