# Star_Pilot / human crew, science-fiction comic edition.
default reduced_fx = False
default discovered_worlds = set()
default sector_title = "深空航道"

init -3 python:
    def crew_portrait(path):
        w, h = renpy.image_size(path)
        return Transform(path, crop=(int(w * .20), 0, int(w * .62), int(h * .43)),
                         xysize=(150, 156))

    def crew_sprite(path, height=510):
        w, h = renpy.image_size(path)
        return Transform(path, xysize=(int(w * height / h), height))

    sector_records = {
        1: ("赤鐵荒原", "紅色地表可能來自鐵氧化物。光譜掃描比肉眼顏色更能辨識礦物，先讓探測器取樣吧。"),
        2: ("潮汐之海", "大片海洋不代表可以直接飲用。我要先測量鹽度、大氣成分與表面溫度。"),
        3: ("雙月綠洲", "這顆類地行星有兩顆月亮。看起來像家，不代表它有和地球一樣的大氣。"),
        4: ("琥珀巨人", "氣體巨行星沒有像地球那樣明確的固體表面。我們只能考慮上層大氣平台。"),
        5: ("霜藍冰原", "冰殼下可能藏著液態海洋；但光靠冰裂縫，還不能證明下面存在生命。"),
        6: ("翡翠星環", "星環由無數冰粒與碎石構成，看似薄薄一道光，近看卻是危險的碎片帶。"),
        7: ("熔火邊境", "熔岩在夜側特別明亮。維持軌道高度，太空衣也不能讓我們直接走進熔岩。"),
        8: ("雙日極光", "雙星系統的光照會隨軌道變化。先計算穩定的接近路線，再決定登陸窗口。"),
        9: ("寂靜環形山", "沒有濃厚大氣的保護，撞擊痕跡會保存很久。隕石坑也是這顆世界的歷史紀錄。"),
        10: ("紫電風暴", "雲層裡有強烈放電。漂亮的閃光不是安全訊號，我們需要繞開風暴核心。"),
        11: ("碧森行星", "綠色只能算線索，不能當成生命的證據。先比較多個波段，再安排地面調查。"),
        12: ("永晝與永夜", "潮汐鎖定讓同一面長期朝向恆星。晨昏交界可能較溫和，還得看大氣如何傳熱。"),
        13: ("金砂衛星群", "這些月亮會影響潮汐與軌道。降落前先同步星曆，免得錯過離開的時機。"),
        26: ("雙月鏡湖", "湖面倒映的雙月，是我們校準地平線與方位的好標記。採樣前保持頭盔密封。"),
        27: ("雙日沙海", "兩個太陽讓影子交錯；別只靠影子判斷方向，跟著慣性導航與信標走。"),
        28: ("極光冰峽", "極光來自帶電粒子與大氣的交互作用。美麗的天空也提醒我們注意輻射讀數。"),
        29: ("冷光菌林", "這些發光構造可能有生物來源。保持距離，避免把地球微生物帶進未知環境。"),
        30: ("黑曜熔原", "熱成像比可見光更能找出危險區域。我已替探測車標出安全通道。"),
        31: ("海上觀測站", "海面平台要隨潮汐調整高度。先和站上的氣象系統交換資料。"),
        32: ("玫瑰晶谷", "晶體的形狀和光譜能提供形成環境的線索；別只挑最閃亮的樣本。"),
        33: ("失落天文臺", "建築對準了某片天空。我們可以比對恆星位置，研究它可能記錄的年代。"),
        34: ("瀑布峽灣", "水流正改變峽谷的形狀。記錄地形與流速，才能挑選安全的降落點。"),
        35: ("紅土前哨", "先檢查太陽能板的積塵。再先進的基地，也得照顧最基本的供電問題。"),
        36: ("玄武之湖", "柱狀岩石常與冷卻收縮有關。這片地形也許保存著古老的火山活動紀錄。"),
        37: ("雲上浮城", "這裡的生活空間靠浮力與控制系統維持；氣壓改變時，平台也必須調整。"),
        38: ("月塵採掘場", "細小月塵會磨損接縫。回艙之前記得走除塵程序，別讓它傷害太空衣密封。"),
        39: ("星光雨林", "未知植物的外觀不能告訴我們是否安全。頭盔保持關閉，空氣先交給儀器分析。"),
        40: ("粉鹽晶岸", "鹽湖的顏色可能與礦物或微生物有關，需要採樣才能分辨。"),
        41: ("霜原熱泉", "冰與熱泉同時出現，表示地下仍有熱源。熱泉邊緣可能脆弱，別靠得太近。"),
        42: ("碎月之濱", "那片碎月帶會改變夜空，也可能帶來落石風險。今晚讓雷達保持警戒。"),
    }

define sector_dissolve = Dissolve(0.45)
define jump_flash = Fade(0.15, 0.1, 0.45, color="#b7f5ff")
define alert_flash = Fade(0.10, 0.04, 0.25, color="#8c2447")

transform scan_sweep:
    ypos 74
    alpha 0.0
    linear 0.3 alpha 0.5
    linear 1.3 ypos 420
    linear 0.3 alpha 0.0

screen sector_scan():
    if not reduced_fx:
        add Solid("#63d9ff", xsize=800, ysize=2) at scan_sweep
    timer 2.0 action Hide("sector_scan")

screen flight_hud():
    if Display_Status:
        frame:
            background Solid("#071727ed")
            xfill True
            ysize 66
            padding (20, 9)
            vbox:
                spacing 5
                hbox:
                    spacing 20
                    text "STAR PILOT 2 / [sector_title]" size 15 color "#8ae5ff"
                    text "航程 [distance] 光年" size 15 color "#c9dbe9"
                hbox:
                    spacing 24
                    text "資金 [money]" size 16
                    text "能源 [power]" size 16 color ("#ffb0ae" if power < 1000 else "#c6f6ff")
                    text "船體 [ship]" size 16 color ("#ffb0ae" if ship < 30 else "#c6f6ff")
                    text "體力 [hp]" size 16
                    text "收益 +[add_money]" size 16
        add Solid("#4bd6e0", xsize=800, ysize=1) ypos 66

screen quick_flight_controls():
    hbox:
        xalign .97
        ypos 408
        spacing 8
        textbutton "快進" action Skip() text_size 13
        textbutton "自動" action Preference("auto-forward", "toggle") text_size 13
        textbutton "存檔" action ShowMenu("save") text_size 13
        textbutton "設定" action ShowMenu("preferences") text_size 13

init 10 python:
    style.default.color = "#e2edf5"
    style.default.size = 20
    style.default.outlines = []
    style.window.background = Solid("#061321ed")
    style.window.xfill = True
    style.window.yalign = 1.0
    style.window.yminimum = 158
    style.window.left_padding = 192
    style.window.right_padding = 24
    style.window.top_padding = 14
    style.window.bottom_padding = 14
    style.say_dialogue.size = 21
    style.say_dialogue.line_spacing = 5
    style.say_label.color = "#81e7f3"
    style.say_label.size = 22
    style.button.background = Solid("#11283cde")
    style.button.hover_background = Solid("#24526a")
    style.button.selected_background = Solid("#285d72")
    style.button.padding = (14, 8)
    style.button_text.color = "#d7edf7"
    style.button_text.hover_color = "#ffffff"
    style.button_text.selected_color = "#81eced"
    style.button_text.size = 20
    style.frame.background = Solid("#081c2eea")
    style.gm_root.background = Solid("#06111fee")
    style.mm_root.background = Transform("images/bgstar.jpg", xysize=(800, 600))


screen send_detective_screen():
    frame:
        background Solid("#061727ed")
        xfill True
        padding (25, 14)
        vbox:
            spacing 4
            text "緊急撤離 / 最後的航行紀錄" size 24 color "#8ae6f3"
            text "拖曳一位船員到右側的地球，送她登上救生艙。" size 18
    text "EMMA" xpos 125 ypos 266 size 16 color "#9ff6dc"
    text "MARY" xpos 225 ypos 266 size 16 color "#cfc8ff"
    text "SELENA" xpos 122 ypos 466 size 16 color "#ffe4a0"
    text "JAMY" xpos 225 ypos 466 size 16 color "#e4c1ef"
    text "地球 / 救生艙目的地" xpos 455 ypos 335 size 20 color "#92e3f3"
    draggroup:
        for crew_name, crew_number, crew_x, crew_y in [("Emma", 1, 100, 100), ("Mary", 2, 200, 100), ("Selena", 3, 100, 300), ("Jamy", 4, 200, 300)]:
            drag:
                drag_name crew_name
                child crew_sprite("images/chara%dAL.png" % crew_number, height=165)
                droppable False
                dragged detective_dragged
                xpos crew_x
                ypos crew_y
        drag:
            drag_name "Earth"
            child Transform("images/earth.jpg", xysize=(240, 180))
            draggable False
            xpos 450
            ypos 140
