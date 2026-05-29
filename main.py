"""
番茄元素时钟 - Pomodoro Tomato Clock
一个可爱的番茄主题时钟 + 番茄钟应用
用 Python + Flet 构建
"""
import asyncio
from datetime import datetime

import flet as ft

# ============================================================
# 常量
# ============================================================
POMODORO_MINUTES = 5  # 默认番茄钟时长（分钟）
POMODORO_SECONDS = POMODORO_MINUTES * 60  # 1500 秒

# 颜色
TOMATO_RED = "#ED4C3B"  # 番茄主体红
LEAF_GREEN = "#33C733"  # 叶子绿
LEAF_DARK = "#2AB82A"  # 深色叶子
STEM_GREEN = "#2D8C2D"  # 茎绿
BTN_GREEN = "#33A733"  # 开始按钮
BTN_ORANGE = "#FF8C1A"  # 暂停按钮
BTN_GRAY = "#8C8C8C"  # 重置按钮


# ============================================================
# 番茄图形
# ============================================================
def build_tomato(timer_text: ft.Text) -> ft.Stack:
    """构建一颗可爱的番茄 Stack 组件"""
    return ft.Stack(
        [
            # 1. 番茄主体（红色圆形）
            ft.Container(
                width=200,
                height=200,
                bgcolor=TOMATO_RED,
                border_radius=100,
            ),
            # 2. 左侧叶子
            ft.Container(
                width=55,
                height=28,
                bgcolor=LEAF_GREEN,
                border_radius=ft.BorderRadius(
                    top_left=28, top_right=28, bottom_left=28, bottom_right=0
                ),
                left=30,
                top=5,
                rotate=ft.Rotate(angle=-0.25),
            ),
            # 3. 右侧叶子
            ft.Container(
                width=55,
                height=28,
                bgcolor=LEAF_DARK,
                border_radius=ft.BorderRadius(
                    top_left=28, top_right=28, bottom_left=28, bottom_right=0
                ),
                left=115,
                top=5,
                rotate=ft.Rotate(angle=0.25),
            ),
            # 4. 顶部小叶
            ft.Container(
                width=35,
                height=35,
                bgcolor=LEAF_GREEN,
                border_radius=17,
                left=80,
                top=-10,
            ),
            # 5. 茎
            ft.Container(
                width=12,
                height=22,
                bgcolor=STEM_GREEN,
                border_radius=6,
                left=94,
                top=-12,
            ),
            # 6. 高光（可爱反光点）
            ft.Container(
                width=24,
                height=24,
                bgcolor=ft.Colors.with_opacity(0.35, ft.Colors.WHITE),
                border_radius=12,
                left=45,
                top=50,
            ),
            # 7. 倒计时文字（居中叠加）
            ft.Container(
                content=timer_text,
                alignment=ft.Alignment(0, 0),
                width=200,
                height=200,
            ),
        ],
        width=200,
        height=210,
    )


# ============================================================
# 主函数
# ============================================================
def main(page: ft.Page):
    """Flet 应用入口"""
    # ---- 页面设置 ----
    page.title = "番茄时钟"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.padding = 20
    page.theme_mode = ft.ThemeMode.LIGHT

    # ---- 状态变量 ----
    remaining = POMODORO_SECONDS
    is_running = False
    countdown_task = None  # 保存倒计时协程引用

    # ---- UI 控件 ----
    # 实时时钟
    clock_text = ft.Text(
        datetime.now().strftime("%H:%M:%S"),
        size=46,
        weight=ft.FontWeight.BOLD,
        color=ft.Colors.BLACK87,
    )

    # 倒计时标签（叠加在番茄上）
    timer_text = ft.Text(
        "25:00",
        size=38,
        weight=ft.FontWeight.BOLD,
        color=ft.Colors.WHITE,
    )

    tomato = build_tomato(timer_text)

    # 状态提示文字
    status_text = ft.Text(
        "倒计时开始",
        size=16,
        color=ft.Colors.BLACK54,
        italic=True,
    )

    # ---- 按钮回调 ----
    def start_timer(e):
        nonlocal is_running, countdown_task
        if is_running:
            return
        is_running = True
        status_text.value = "专注中..."
        page.update()
        countdown_task = page.run_task(_countdown)

    def pause_timer(e):
        nonlocal is_running
        is_running = False
        status_text.value = "已暂停"
        page.update()

    def reset_timer(e):
        nonlocal remaining, is_running
        is_running = False
        remaining = POMODORO_SECONDS
        mins, secs = divmod(remaining, 60)
        timer_text.value = f"{mins:02d}:{secs:02d}"
        status_text.value = "准备开始"
        page.update()

    # ---- 倒计时循环 ----
    async def _countdown():
        nonlocal remaining, is_running
        while is_running and remaining > 0:
            await asyncio.sleep(1)
            if not is_running:  # 检查是否被暂停
                break
            remaining -= 1
            mins, secs = divmod(remaining, 60)
            timer_text.value = f"{mins:02d}:{secs:02d}"
            page.update()

        # 倒计时结束
        if remaining <= 0 and is_running:
            is_running = False
            status_text.value = "完成！"
            page.update()
            # 弹窗提示
            await _show_done_dialog()

    # ---- 完成弹窗 ----
    async def _show_done_dialog():
        dlg = ft.AlertDialog(
            title=ft.Text("时间到！🍅"),
            content=ft.Text("休息一下吧～"),
            actions=[
                ft.TextButton("知道啦", on_click=lambda e: close_dialog(dlg)),
            ],
        )
        page.dialog = dlg
        dlg.open = True
        page.update()

    def close_dialog(dlg):
        dlg.open = False
        page.update()

    # ---- 实时时钟更新循环 ----
    async def clock_loop():
        while True:
            clock_text.value = datetime.now().strftime("%H:%M:%S")
            page.update()
            await asyncio.sleep(1)

    # ---- 组装页面 ----
    page.add(
        ft.Container(height=10),  # 顶部留白
        clock_text,
        ft.Container(height=10),
        status_text,
        ft.Container(height=20),
        tomato,
        ft.Container(height=25),
        ft.Row(
            [
                ft.Button(
                    "开始",
                    on_click=start_timer,
                    style=ft.ButtonStyle(
                        bgcolor=BTN_GREEN,
                        color="white",
                        shape=ft.RoundedRectangleBorder(radius=10),
                    ),
                ),
                ft.Button(
                    "暂停",
                    on_click=pause_timer,
                    style=ft.ButtonStyle(
                        bgcolor=BTN_ORANGE,
                        color="white",
                        shape=ft.RoundedRectangleBorder(radius=10),
                    ),
                ),
                ft.Button(
                    "重置",
                    on_click=reset_timer,
                    style=ft.ButtonStyle(
                        bgcolor=BTN_GRAY,
                        color="white",
                        shape=ft.RoundedRectangleBorder(radius=10),
                    ),
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=15,
        ),
    )

    # 启动实时时钟
    page.run_task(clock_loop)


# ============================================================
# 入口
# ============================================================
if __name__ == "__main__":
    ft.run(main)
