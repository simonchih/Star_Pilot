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
        store.iname = "Test Captain"
        store.shipname = "Starlight"
        store.n = "Test Planet"
        store.p = ""
        store.pmoney = 2000
        store.r = sector
        store.discovered_worlds = set()
        store.sector_title = sector_records.get(sector, ("Deep Space Encounter", ""))[0]

label _art_event_stop:
    $ art_event_complete = True
    pause
    jump _art_event_stop

label _art_crew_preview:
    scene bg universe
    show expression crew_sprite("images/chara%dAL.png" % (preview_index + 1)) as preview_crew at right
    $ renpy.say([e, m, s, j][preview_index], "Suit seals secure. Life support online. Captain, we're ready to explore the next sector.")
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
            click "Maybe next time"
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
            click "Buy"
            assert eval (ship == 200 and money == 95000)
        elif eval sector == 22:
            click "Yes"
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
        click "Buy operating rights"
        advance until screen "choice"
        assert eval (pbuy and add_money == 100 and money == 98000)
        click "Prospect for energy"
        advance until screen "choice"
        assert eval hp == 80
        click "Take shore leave"
        advance until screen "choice"
        assert eval hp == 100
        click "Visit the kitchen"
        advance until screen "choice"
        click "Delicious! A real treat."
        advance until screen "choice"
        assert eval money == 94300

    testcase homecoming:
        $ art_test_state()
        $ power = 60000
        run Jump("major")
        advance until screen "choice"
        click "Yes"
        advance until screen "choice"
        click "Sacrifice myself to save a crewmate"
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
        click "Reduce Flashes"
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
