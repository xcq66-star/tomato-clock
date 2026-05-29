# 番茄元素时钟

一个可爱的番茄主题时钟 + 番茄钟应用，用 **Python + Flet** 构建。

## 功能

- 实时数字时钟（HH:MM:SS）
- 番茄钟倒计时（默认 25 分钟）
- 开始 / 暂停 / 重置按钮
- 倒计时结束后弹窗提醒
- 可爱的番茄主题界面

## 项目文件

| 文件 | 说明 |
|------|------|
| `main.py` | 应用全部代码（~160 行） |
| `README.md` | 本说明文件 |

## 在电脑上运行

### 1. 安装 Flet

```bash
pip install flet
```

### 2. 运行应用

```bash
python main.py
```

你会看到：
- 顶部：实时时间
- 中间：一颗可爱的番茄，上面显示倒计时
- 底部：开始 / 暂停 / 重置按钮

## 打包成 Android APK

Flet 支持直接打包 APK，但需要先安装 Flutter SDK。

### 1. 安装 Flutter SDK

参考 [Flutter 官方文档](https://docs.flutter.dev/get-started/install) 安装 Flutter。

### 2. 安装 Android 相关工具（如果还没装）

```bash
flutter doctor --android-licenses
```

### 3. 用 Flet 打包

```bash
flet build apk
```

编译成功后，APK 文件位于 `build/apk/` 目录下。

### 4. 安装到手机

将 APK 传到手机并打开安装。

> 手机需要**允许安装未知来源应用**（设置 → 安全 中开启）。

## 如何修改番茄钟时长

打开 `main.py`，找到这行：

```python
POMODORO_MINUTES = 25
```

改成你想要的分钟数即可。
