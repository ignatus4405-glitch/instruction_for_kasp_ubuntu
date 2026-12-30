# -*- coding: utf-8 -*-
"""Помеченные схемы добавления компьютеров Active Directory в Web Console.

Все изображения нарисованы программно. Это не скриншоты KSC 17: адреса,
учётные записи и состояние окон являются учебными примерами.
"""
import os

from PIL import Image, ImageDraw

from draw_schemes import F, GREY, STEEL, WHITE, rbox, text_center

OUT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "assets"))
W, H = 1400, 900
BLUE = "#2E74B5"
LIGHT = "#EAF1F8"
PALE = "#F4F6FA"
BORDER = "#C6CEDA"
ORANGE = "#C0551A"
GREEN = "#2E7D32"
DARK = "#172B4D"


def text(d, xy, value, size=22, fill=DARK, bold=False):
    d.text(xy, value, font=F(size, bold), fill=fill)


def centered(d, cx, y, value, size=22, fill=DARK, bold=False):
    text_center(d, cx, y, value, F(size, bold), fill)


def button(d, box, value, primary=True, size=22):
    x0, y0, x1, y1 = box
    rbox(d, box, radius=10, fill=STEEL if primary else WHITE,
         outline=STEEL if primary else BORDER, width=2)
    centered(d, (x0 + x1) / 2, y0 + (y1 - y0 - size) / 2 - 3,
             value, size, WHITE if primary else STEEL, True)


def field(d, box, value="", size=22):
    x0, y0, x1, y1 = box
    rbox(d, box, radius=8, fill=WHITE, outline=BORDER, width=2)
    if value:
        text(d, (x0 + 18, y0 + (y1 - y0 - size) / 2 - 3), value, size, DARK)


def marker(d, cx, cy, number):
    r = 19
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=ORANGE, outline=WHITE, width=2)
    centered(d, cx, cy - 14, str(number), 23, WHITE, True)


def highlight(d, box, number, marker_xy=None):
    rbox(d, box, radius=10, fill=None, outline=ORANGE, width=4)
    x0, y0, x1, y1 = box
    marker(d, *(marker_xy or (x1 - 2, y0 + 2)), number)


def browser(title, subtitle="", footer="", title_size=34):
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)
    rbox(d, (15, 15, 1385, 885), radius=12, fill=WHITE, outline=BORDER, width=2)
    # Browser chrome.
    d.rounded_rectangle((15, 15, 1385, 90), radius=12, fill="#E8EDF5")
    d.rectangle((15, 65, 1385, 90), fill="#E8EDF5")
    for x, color in [(48, "#F26D6D"), (82, "#F2C24B"), (116, "#62C454")]:
        d.ellipse((x - 10, 43 - 10, x + 10, 43 + 10), fill=color)
    rbox(d, (160, 30, 1110, 72), radius=20, fill=WHITE, outline=BORDER, width=1)
    text(d, (185, 40), "https://ksc01.company.local:8080", 18, GREY)
    text(d, (1140, 40), "Web Console 17", 18, GREEN, True)
    # Sidebar.
    d.rectangle((20, 90, 340, 883), fill=STEEL)
    text(d, (40, 112), "Kaspersky", 30, WHITE, True)
    text(d, (40, 148), "Security Center", 30, WHITE, True)
    d.line((40, 195, 310, 195), fill="#6C7FA3", width=2)
    for y, value in [(220, "Мониторинг"), (265, "Устройства")]:
        text(d, (55, y), value, 23, WHITE)
    text(d, (55, 300), "Обнаружение устройств", 18, WHITE, True)
    text(d, (55, 330), "и развертывание", 18, WHITE, True)
    text(d, (70, 375), "– Обнаружение устройств", 17, WHITE)
    text(d, (70, 420), "– Развертывание", 19, WHITE)
    text(d, (70, 450), "и назначение", 19, WHITE)
    text(d, (55, 510), "Операции", 23, WHITE)
    text(d, (55, 555), "Параметры", 23, WHITE)
    d.line((40, 785, 310, 785), fill="#6C7FA3", width=2)
    text(d, (45, 820), "ksc · Главный администратор", 17, WHITE)
    if title:
        text(d, (370, 115), title, title_size, STEEL, True)
    if subtitle:
        text(d, (370, 165), subtitle, 20, GREY)
    if footer:
        text(d, (370, 840), footer, 17, GREY)
    return img, d


def menu():
    img, d = browser(
        "Контроллеры доменов",
        "Обнаружение устройств и развертывание  /  Обнаружение устройств",
        "Схема интерфейса Web Console 17; формулировки могут незначительно отличаться.")
    # Left navigation and the current submenu are the first two targets.
    highlight(d, (35, 292, 340, 357), 1, (337, 315))
    highlight(d, (45, 365, 340, 405), 2, (337, 382))
    for x, value, width in [(365, "Контроллеры доменов", 335),
                            (720, "Сети Windows", 230),
                            (970, "IP-диапазоны", 230)]:
        button(d, (x, 195, x + width, 255), value, False, 20)
    highlight(d, (365, 195, 700, 255), 3, (680, 200))
    rbox(d, (365, 285, 1330, 585), radius=12, fill=WHITE, outline=BORDER, width=2)
    centered(d, 848, 365, "Контроллеры домена не добавлены", 30, STEEL, True)
    centered(d, 848, 425, "Нажмите «Параметры опроса», чтобы добавить домен.", 22, GREY)
    button(d, (365, 640, 700, 710), "Параметры опроса", True, 24)
    img.save(os.path.join(OUT_DIR, "fig_domain_menu.png"), dpi=(200, 200))


def settings():
    img, d = browser(
        "Контроллеры доменов", "Обнаружение устройств  /  Контроллеры доменов",
        "Сначала включите опрос, затем добавьте контроллер домена.")
    button(d, (970, 110, 1325, 180), "Параметры опроса", True, 24)
    highlight(d, (970, 110, 1325, 180), 1, (1305, 120))
    rbox(d, (365, 225, 1330, 770), radius=12, fill=WHITE, outline=BORDER, width=2)
    text(d, (405, 255), "Параметры опроса контроллеров домена", 28, STEEL, True)
    highlight(d, (395, 300, 1305, 390), 2, (1285, 320))
    text(d, (415, 335), "Включить опрос контроллеров домена", 22, DARK)
    text(d, (950, 335), "Включено", 21, GREEN, True)
    rbox(d, (1130, 320, 1260, 370), radius=25, fill=BLUE, outline=BLUE, width=1)
    d.ellipse((1200, 327, 1252, 363), fill=WHITE)
    d.line((405, 425, 1295, 425), fill=BORDER, width=2)
    text(d, (405, 465), "Опросить указанные домены", 27, STEEL, True)
    button(d, (1075, 445, 1295, 515), "Добавить", True, 23)
    highlight(d, (1075, 445, 1295, 515), 3, (1275, 455))
    d.rectangle((410, 555, 1295, 605), fill=LIGHT)
    text(d, (425, 565), "Адрес контроллера домена", 21, STEEL, True)
    text(d, (850, 565), "Тип", 21, STEEL, True)
    text(d, (425, 640), "Домены не добавлены — нажмите «Добавить».", 21, GREY)
    img.save(os.path.join(OUT_DIR, "fig_domain_settings.png"), dpi=(200, 200))


def add():
    img, d = browser("", "", "")
    # A modal dialog over the console.
    rbox(d, (250, 120, 1150, 825), radius=12, fill=WHITE, outline=STEEL, width=3)
    text(d, (290, 155), "Добавление контроллера домена", 31, STEEL, True)
    text(d, (1090, 155), "×", 34, GREY)
    labels = ["Тип контроллера домена", "Адрес контроллера домена",
              "Имя пользователя", "Пароль"]
    values = ["Active Directory", "dc01.company.local", "COMPANY\\ksc_reader", "••••••••••••"]
    ys = [245, 395, 520, 645]
    for i, (label, value, y) in enumerate(zip(labels, values, ys), 1):
        text(d, (295, y - 35), label, 20, GREY)
        field(d, (295, y, 1105, y + 65), value, 22)
        marker(d, 1095, y + 32, i)
    button(d, (610, 755, 835, 815), "Отмена", False, 22)
    button(d, (865, 755, 1115, 815), "Сохранить", True, 22)
    highlight(d, (865, 755, 1115, 815), 5, (1100, 765))
    img.save(os.path.join(OUT_DIR, "fig_domain_add.png"), dpi=(200, 200))


def start():
    img, d = browser(
        "Параметры опроса контроллеров домена", "Контроллеры доменов",
        "Сначала сохраните параметры, затем запустите опрос вручную.")
    rbox(d, (365, 225, 1330, 790), radius=12, fill=WHITE, outline=BORDER, width=2)
    text(d, (415, 260), "Включить опрос контроллеров домена", 22, DARK)
    text(d, (950, 260), "Включено", 21, GREEN, True)
    rbox(d, (1130, 250, 1260, 300), radius=25, fill=BLUE, outline=BLUE, width=1)
    d.ellipse((1200, 257, 1252, 293), fill=WHITE)
    d.line((405, 340, 1295, 340), fill=BORDER, width=2)
    text(d, (405, 375), "Опросить указанные домены", 27, STEEL, True)
    d.rectangle((410, 430, 1295, 480), fill=LIGHT)
    for x, value in [(425, "Адрес"), (795, "Тип"), (1050, "Состояние")]:
        text(d, (x, 440), value, 21, STEEL, True)
    for x, value in [(425, "dc01.company.local"), (795, "Active Directory"), (1050, "Подключен")]:
        text(d, (x, 505), value, 21, GREEN if x == 1050 else DARK, x == 1050)
    d.line((410, 550, 1295, 550), fill=BORDER, width=2)
    text(d, (415, 595), "Последний опрос: не выполнен", 21, GREY)
    button(d, (695, 675, 975, 750), "Сохранить", False, 23)
    highlight(d, (695, 675, 975, 750), 1, (955, 685))
    button(d, (1000, 675, 1305, 750), "Начать опрос", True, 23)
    highlight(d, (1000, 675, 1305, 750), 2, (1285, 685))
    img.save(os.path.join(OUT_DIR, "fig_domain_start.png"), dpi=(200, 200))


def results():
    img, d = browser(
        "Нераспределенные устройства",
        "Устройства  /  Нераспределенные устройства",
        "Статус «Нет агента» ожидаем: опрос добавил устройство, но Агент ещё не установлен.",
        title_size=28)
    # Devices in the left menu and the move action.
    highlight(d, (35, 250, 340, 295), 1, (295, 260))
    button(d, (945, 110, 1325, 180), "Переместить в группу", True, 22)
    highlight(d, (945, 110, 1325, 180), 3, (1305, 120))
    rbox(d, (365, 210, 1330, 260), radius=8, fill=LIGHT, outline=None, width=0)
    text(d, (390, 220), "Найдено компьютеров: 3. Отметьте нужные флажками.", 21, GREY)
    d.rectangle((365, 305, 1330, 360), fill=LIGHT)
    for x, value in [(385, "✓"), (440, "Устройство"), (680, "DNS-имя"),
                     (965, "ОС"), (1210, "Агент")]:
        text(d, (x, 318), value, 21, STEEL, True)
    rows = [("pc-01", "pc-01.company.local", "Windows 11"),
            ("pc-02", "pc-02.company.local", "Windows 11"),
            ("srv-db-01", "srv-db-01.company.local", "Windows Server 2022")]
    for i, (name, dns, os_name) in enumerate(rows):
        y = 365 + i * 80
        if i % 2 == 0:
            d.rectangle((365, y, 1330, y + 80), fill=PALE)
        field(d, (385, y + 20, 415, y + 50), "✓", 20)
        text(d, (440, y + 22), name, 22, STEEL, True)
        text(d, (680, y + 22), dns, 20, DARK)
        text(d, (965, y + 22), os_name, 20, DARK)
        text(d, (1195, y + 22), "Нет агента", 19, ORANGE)
    highlight(d, (365, 305, 1330, 605), 2, (375, 360))
    rbox(d, (365, 635, 1330, 785), radius=10, fill="#FFF4E8", outline=ORANGE, width=2)
    text(d, (390, 655), "Следующее окно: «Переместить в группу»", 23, STEEL, True)
    text(d, (390, 700), "Выберите «Управляемые устройства» или подгруппу → «ОК».", 21, DARK)
    img.save(os.path.join(OUT_DIR, "fig_domain_results.png"), dpi=(200, 200))


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    menu()
    settings()
    add()
    start()
    results()
    print("domain figures written")
