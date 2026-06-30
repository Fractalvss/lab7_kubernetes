# Лабораторная работа 7. Kubernetes и Rolling Update

## Задача
Куберизировать приложение Flask+Redis. Создать манифесты для деплоя и сетевых сервисов. Выполнить Rolling Update приложения.

## Структура
- `app.py`, `Dockerfile`, `requirements.txt` - исходный код Flask приложения
- `manifests/` - папка с YAML манифестами для Kubernetes (Deployments и Services)
- `screenshots/` - скриншоты, демонстрирующие успешное выполнение работы

## Как запустить
1. Установить minikube и kubectl
2. Запустить кластер:
```bash 
minikube start --vm-driver=docker
```
3. Собрать образы внутри minikube:
   ```bash
   sudo docker build -t flask:v1 .
   minikube image load flask:v1
   minikube image load redis:alpine
   ```
4. Применить манифесты:
   ```bash
   kubectl apply -f manifests/
   ```
5. Проверить работу:
   ```bash
   curl $(minikube ip):30080
   ```

## Rolling Update
### Для обновления на версию v2:
1. Изменить код в `app.py`
2. Собрать новый образ:
```bash
sudo docker build -t flask:v2 .
```
3. Загрузить в minikube: 
```bash
minikube image load flask:v2
```
4. Обновить deployment: 
```bash
kubectl set image deployment/flask-app flask=flask:v2
```
5. Kubernetes сам плавно заменит старые поды на новые без простоя сервиса

## Результат
- Приложение успешно развернуто в 3 репликах
- Redis доступен внутри кластера по DNS имени redis-service
- Rolling Update успешно протестирован: приложение обновлено с v1 на v2 без простоя
- Балансировка нагрузки работает: запросы распределяются между подами

## Проверка
```bash
# Проверка подов
kubectl get pods

# Проверка сервисов
kubectl get services

# Проверка работы приложения
curl $(minikube ip):30080
```

## Скриншоты

### Kubernetes Pods
![Kubernetes Pods](screenshots/pods.png)

### Kubernetes Services
![Kubernetes Services](screenshots/services.png)

### Flask App V2 (Rolling Update)
![Flask V2](screenshots/curl_v2.png)


