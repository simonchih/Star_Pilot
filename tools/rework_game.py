from pathlib import Path
import re
root = Path(__file__).resolve().parents[1]
p=root/'game/script.rpy'
s=(root/'art_refresh/original_code/script.rpy').read_text(encoding='utf-8')
s=re.sub(r'window_left_padding=\d+,show_side_image=Image\("(images/[^\"]+)", xalign=[\d.]+, yalign=1.0\)',r'window_left_padding=192, show_side_image=crew_portrait("\1")',s)
s=s.replace('show_side_image=crew_portrait("images/chara1BU0.png")','show_side_image=crew_portrait("images/c1.png")')
s=re.sub(r'(?m)^(image bg \w+\s*=)\s*"([^"]+)"',r'\1 Transform("\2", xysize=(800, 600))',s)
s=re.sub(r'(?m)^(image girl\d \w+\s*=)\s*(?:Transform\("([^"]+)", zoom=0.65\)|"([^"]+)")',lambda m:m[1]+' crew_sprite("'+(m[2] or m[3])+'")',s)
s=s.replace('hide girl1 norma\n','hide girl1 normal\n')
s=s.replace('if power > 60000:', 'if power >= 60000:')
s=s.replace('    scene bg universe\n','    scene bg universe\n    with sector_dissolve\n    $ discovered_worlds = set()\n    $ sector_title = "深空航道"\n',1)
s=s.replace('    e1 "請問艦長，您還記得自己的名字是？"','    e1 "太空衣的氣密與氧氣循環都正常。青色燈條代表生命維持系統在線，我們會陪您一起回家。"\n    e1 "請問艦長，您還記得自己的名字是？"')
s=s.replace('            j "要返回地球需要找到回地球的蟲洞"','            j "我們正尋找通往地球的躍遷窗口。蟲洞航行是這艘船的科幻技術，不是已經證實的現實交通方式。"')
s=s.replace('                "妳們為什麼這樣穿？":\n                    j "艦上的人是西元2000的粉絲，所以這樣穿，算是復古裝囉~"','                "太空衣有哪些功能？":\n                    j "我們穿的是同系列艙外太空衣：白色外甲保護身體，深藍關節層方便活動，頭盔內循環供氧。"\n                    j "手腕顯示氧量與輻射讀數。漂亮的星球不一定適合呼吸，所以登陸前別急著打開面罩。"')
s=s.replace('        scene bg earth \n','        scene bg earth\n        $ sector_title = "地球 / 歸航"\n        play sound "audio/warp.wav"\n        with (sector_dissolve if reduced_fx else jump_flash)\n')
s=s.replace('        e "來到地球，我們的家了"','        e "來到地球，我們的家了。藍色海洋和白色雲帶……這次星圖與光譜都確認無誤。"')
s=s.replace('        "*^*(^(&*&**^($~~~嗶嗶嗶~~~"','        play sound "audio/alert.wav"\n        with (sector_dissolve if reduced_fx else alert_flash)\n        "警報劃破艦橋的寂靜。躍遷留下的結構損傷正在擴大，救生艙啟動緊急程序。"')
s=s.replace('        e "發現[n]星"','        if r in sector_records:\n            $ sector_title = sector_records[r][0]\n            show screen sector_scan\n            e "發現[n]星。這片區域，暫時命名為「[sector_title]」。"\n            if r not in discovered_worlds:\n                $ discovered_worlds.add(r)\n                $ survey_note = sector_records[r][1]\n                j "[survey_note]"\n        else:\n            e "發現[n]星"')
s=s.replace('            s "準備登陸[n]星"','            s "準備接近[n]星。登陸艙或觀測平台已待命，先完成環境掃描再開艙。"')
s=s.replace('    $money += add_money','    $money += add_money\n    $ sector_title = sector_records.get(r, ("深空事件", ""))[0]\n\nlabel resolve_sector:')
s=re.sub(r'(?m)^(\s*)scene bg ((?:p\d+|ap\d+|ac\d+|casino))\s*$',r'\1scene bg \2\n\1with sector_dissolve',s)
for image in ('blackh','zerg','zerg2'):
 s=s.replace('scene bg '+image+'\n','scene bg '+image+'\n            play sound "audio/alert.wav"\n            with (sector_dissolve if reduced_fx else alert_flash)\n' if image in ('blackh','zerg2') else 'scene bg '+image+'\n        play sound "audio/alert.wav"\n        with (sector_dissolve if reduced_fx else alert_flash)\n')
s=s.replace('            " SHIP = [ship] (-50)"','            " SHIP = [ship] (-10)"',1)
s=s.replace('            j "黑洞可以將任何東西都吸入，甚至是光也逃不了"','            j "一旦越過黑洞的事件視界，連光也無法逃出；但在足夠遠的地方，仍能有穩定軌道。"\n            j "我們必須留在安全距離，別把發光的吸積盤誤認為黑洞本身。"')
s=s.replace('            e "緊急事件！ [shipname]遭到黑洞吸入，需要大批能源才能脫離…"','            e "緊急事件！[shipname]偏離安全軌道，正在接近黑洞；我們還在事件視界外，立刻啟動脫離推進！"\n            s "鎖定逃逸航向！這次必須消耗大量能源，所有人繫緊安全帶。"')
s=s.replace('label kitchen:\n    show','label kitchen:\n    m "太空衣的補水接頭已消毒。等艙內氣壓穩定，再打開面罩吃飯；今天也要平安返航。"\n    show')
s=s.replace('                $ ship = 0\n                 " SHIP', '                $ ship = 0\n                 " SHIP')
s=re.sub(r'child\s+Transform\("images/chara(\d)AL.png", zoom=0.2\)',r'child crew_sprite("images/chara\1AL.png", height=165)',s)
s=s.replace('child  Transform("images/earth.jpg", zoom=0.2)','child Transform("images/earth.jpg", xysize=(240, 180))')
s=s.replace('    "請問您要送誰回地球？"','    "把一位船員拖曳到右側的地球，送她登上救生艙。這個決定，會成為最後的航行紀錄。"')
p.write_text(s,encoding='utf-8')
# Replace screens while preserving save/load and preferences functionality.
p=root/'game/screens.rpy';s=(root/'art_refresh/original_code/screens.rpy').read_text(encoding='utf-8')
start=s.index('screen say(');end=s.index('##############################################################################',start)
s=s[:start]+'''screen say(who, what, side_image=None, two_window=False):
    use flight_hud
    window:
        id "window"
        vbox:
            spacing 7
            if who:
                text who id "who"
            text what id "what"
    add Solid("#4ad4e6", xsize=800, ysize=2) ypos 442
    if side_image:
        add side_image xpos 22 yalign 1.0
    use quick_flight_controls


'''+s[end:]
start=s.index('screen choice(');end=s.index('init -2 python:',start)
s=s[:start]+'''screen choice(items):
    use flight_hud
    frame:
        background Solid("#061525ed")
        xalign .5
        yalign .55
        xsize 630
        padding (18, 16)
        vbox:
            spacing 8
            text "艦長，請下達指令" size 18 color "#76dfed"
            for item in items:
                if item.action:
                    textbutton item.caption:
                        action item.action
                        xfill True
                        text_size 20
                else:
                    text item.caption size 19


'''+s[end:]
start=s.index('screen main_menu(');end=s.index('init -2 python:',start)
s=s[:start]+'''screen main_menu():
    tag menu
    add Transform("images/bgstar.jpg", xysize=(800, 600))
    frame:
        background Solid("#061321c9")
        xpos 458
        ypos 60
        xsize 316
        padding (22, 22)
        vbox:
            spacing 9
            text "DEEP SPACE CHRONICLES" size 12 color "#79d8ed"
            text "STAR\\nPILOT" size 51 bold True color "#f3faff"
            text "星際迷航員 · 歸航計畫" size 19 color "#a8daee"
            null height 15
            textbutton "開始遊戲" action Start() xfill True
            textbutton "載入遊戲" action ShowMenu("load") xfill True
            textbutton "偏好設定" action ShowMenu("preferences") xfill True
            textbutton "製作與素材" action ShowMenu("source") xfill True
            textbutton "離開" action Quit(confirm=True) xfill True
    text "探索未知星域，帶領妳們平安返航。" xpos 26 ypos 557 size 17 color "#c5e8f4"


'''+s[end:]
start=s.index('screen source(');end=s.index('##############################################################################',start)
s=s[:start]+'''screen source():
    tag menu
    add Transform("images/bgstar.jpg", xysize=(800, 600))
    frame:
        xalign .5
        yalign .5
        xsize 700
        padding (26, 24)
        vbox:
            spacing 14
            text "STAR PILOT / 製作與素材" size 25 color "#8ae7f3"
            text "原作：FIC\\n科幻漫畫改版：四位人類女性船員、統一太空衣與全新星域美術。" size 19
            text "本版視覺素材以 AI 生成並整合。\\n音樂沿用原作：HAL MIDI（halmidi.com）。" size 19
            text "真實天文知識與架空冒險並存；蟲洞航行、能源數值及外星文明屬遊戲設定。" size 18
            text "天文參考：NASA Science / Black Holes、Exoplanets。" size 16
            textbutton "返回" action Return() xalign 1.0


'''+s[end:]
s=s.replace('textbutton _("Joystick...") action ShowMenu("joystick_preferences")','textbutton "減少閃光特效" action ToggleVariable("reduced_fx")')
p.write_text(s,encoding='utf-8')
p=root/'game/options.rpy';s=p.read_text(encoding='utf-8');s=s.replace('    build.include_update = False','    build.include_update = False\n    build.classify("art_refresh/**", None)\n    build.classify("game/art_tests.rpy", None)\n    build.classify("game/art_tests.rpyc", None)');p.write_text(s,encoding='utf-8')
print('Story, screens and build rules updated.')
