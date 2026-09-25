# Development-only tests; excluded from distributions.
init python:
    def art_test_state(sector=1, first_visit=False, funds=100000):
        store.art_event_complete = False
        store.hp = 100
        store.ship = 150
        store.money = funds
        store.power = 10000
        store.add_money = 0
        store.distance = 1
        store.first = first_visit
        store.first_r23 = first_visit
        store.first_r24 = first_visit
        store.first_r25 = first_visit
        store.store_oil = True
        store.pbuy = False
        store.Display_Status = True
        store.iname = "測試艦長"
        store.shipname = "星辰號"
        store.n = "測試星"
        store.p = ""
        store.pmoney = 2000
        store.r = sector
        store.discovered_worlds = set()
        store.sector_title = sector_records.get(sector, ("深空事件", ""))[0]

label _art_event_stop:
    $ art_event_complete = True
    pause
    jump _art_event_stop

label _art_crew_preview:
    scene bg universe
    show expression crew_sprite("images/chara%dAL.png" % (preview_index + 1)) as preview_crew at right
    $ renpy.say([e, m, s, j][preview_index], "太空衣氣密正常，生命維持系統在線。艦長，我們已準備好探索下一片星域。")
    pause
    return


testsuite art_review:
    setup:
        $ _test.screenshot_directory = config.basedir + "/art_refresh/screenshots"
        $ config.label_overrides["random_bg"] = "_art_event_stop"
        run Start()

    testcase worlds:
        parameter sector = list(range(1, 14)) + list(range(26, 43))
        $ art_test_state(sector)
        run Jump("resolve_sector")
        advance until screen "choice"
        assert eval (sector in discovered_worlds)
        assert eval renpy.showing("bg p%d" % sector if sector <= 13 else "bg ap%d" % (sector - 25))
        if eval sector in (3, 6, 26, 33, 42):
            screenshot ("sector_%02d.png" % sector)

    testcase events:
        parameter sector = list(range(14, 26))
        $ art_test_state(sector)
        run Jump("resolve_sector")
        advance until screen "choice" or eval art_event_complete
        if eval sector == 14:
            assert eval renpy.showing("bg casino")
            click "算了，下次吧"
        elif eval sector == 15:
            assert eval renpy.showing("bg zerg")
        elif eval sector == 16:
            assert eval money < 100000
        elif eval sector == 17:
            assert eval money > 100000
        elif eval sector == 18:
            assert eval power < 10000
        elif eval sector == 19:
            assert eval power > 10000
        elif eval sector == 20:
            assert eval renpy.showing("bg ac3")
        elif eval sector == 21:
            click "購買"
            assert eval (ship == 200 and money == 95000)
        elif eval sector == 22:
            click "是"
            assert eval (ship == 300 and money == 70000)
        elif eval sector == 23:
            assert eval (ship < 150 and renpy.showing("bg zerg2"))
        elif eval sector == 24:
            assert eval money < 100000
        elif eval sector == 25:
            assert eval (power < 10000 and renpy.showing("bg blackh"))
            screenshot "black_hole.png"

    testcase first_encounters:
        parameter sector = [3, 23, 24, 25]
        $ art_test_state(sector, first_visit=True)
        run Jump("resolve_sector")
        advance until screen "choice" or eval art_event_complete
        assert eval not (first if sector == 3 else getattr(store, "first_r%d" % sector))

    testcase landed_actions:
        $ art_test_state()
        run Jump("onp")
        click "購買經營權"
        advance until screen "choice"
        assert eval (pbuy and add_money == 100 and money == 98000)
        click "探堪能源"
        advance until screen "choice"
        assert eval hp == 80
        click "放假去"
        advance until screen "choice"
        assert eval hp == 100
        click "去廚房"
        advance until screen "choice"
        click "做的好吃，真是難得的美味"
        advance until screen "choice"
        assert eval money == 94300

    testcase homecoming:
        $ art_test_state()
        $ power = 60000
        run Jump("major")
        advance until screen "choice"
        click "是"
        advance until screen "choice"
        click "捨身救人，選擇自己以外的人"
        advance until screen "send_detective_screen"
        screenshot "rescue.png"
        drag pos (120, 130) to pos (470, 170)
        assert eval (detective == "Emma" and earth == "Earth")

    testcase crew:
        parameter crew_number = [0, 1, 2, 3]
        $ art_test_state()
        $ preview_index = crew_number
        run Jump("_art_crew_preview")
        assert screen "say"
        screenshot ("crew_%d.png" % crew_number)

    testcase interfaces:
        $ art_test_state()
        run Jump("onp")
        run ShowMenu("preferences")
        click "減少閃光特效"
        assert eval reduced_fx
        run Return()
        run ShowMenu("source")
        assert screen "source"
        screenshot "credits.png"
        run Return()
        run MainMenu(confirm=False)
        assert screen "main_menu"
        screenshot "main_menu.png"
        $ config.label_overrides.pop("random_bg", None)
