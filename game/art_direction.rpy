# Star_Pilot / human crew, science-fiction comic edition.
default reduced_fx = False
default discovered_worlds = set()
default sector_title = "Deep Space Route"

init -3 python:
    def crew_portrait(path):
        w, h = renpy.image_size(path)
        return Transform(path, crop=(int(w * .20), 0, int(w * .62), int(h * .43)),
                         xysize=(150, 156))

    def crew_sprite(path, height=510):
        w, h = renpy.image_size(path)
        return Transform(path, xysize=(int(w * height / h), height))

    sector_records = {
        1: ("Iron Wastes", "The red surface may contain iron oxides. Spectral scans identify minerals more reliably than color alone. Let's send a probe for samples."),
        2: ("Tidal Seas", "A vast ocean isn't necessarily drinkable. I'll measure its salinity, the atmosphere, and the surface temperature first."),
        3: ("Twin-Moon Oasis", "This terrestrial planet has two moons. Looking like home doesn't mean it has an Earth-like atmosphere."),
        4: ("Amber Giant", "Gas giants have no well-defined solid surface like Earth's. We can only consider platforms in the upper atmosphere."),
        5: ("Blue Frost Plains", "A liquid ocean may lie beneath the ice. Cracks in the surface alone don't prove there's life below."),
        6: ("Emerald Rings", "Those rings contain countless ice particles and rocks. A thin band of light from afar becomes a dangerous debris field up close."),
        7: ("Molten Frontier", "Lava shines brightly on the night side. Maintain orbital altitude. Even spacesuits won't let us walk into lava."),
        8: ("Binary Aurora", "Light in a binary system changes with the orbits. Let's plot a stable approach before choosing a landing window."),
        9: ("Silent Craters", "Without a thick atmosphere, impact scars can last a long time. These craters preserve this world's history."),
        10: ("Violet Storms", "Powerful discharges fill the clouds. Pretty flashes don't mean it's safe. We need to avoid the storm's core."),
        11: ("Verdant World", "Green is a clue, not proof of life. Let's compare several spectral bands before planning a ground survey."),
        12: ("Eternal Day and Night", "Tidal locking keeps one side facing the star. The twilight zone may be milder, depending on how the atmosphere carries heat."),
        13: ("Golden Moons", "These moons influence tides and orbits. Synchronize our orbital charts before landing so we don't miss our departure window."),
        26: ("Twin-Moon Lake", "The moons reflected in the lake help us calibrate the horizon and our bearings. Keep your helmet sealed while preparing to sample."),
        27: ("Twin-Sun Dunes", "Two suns cast crossing shadows. Don't navigate by shadows alone. Follow inertial navigation and the beacons."),
        28: ("Aurora Ice Canyon", "Auroras come from charged particles interacting with the atmosphere. That beautiful sky reminds us to watch our radiation readings."),
        29: ("Glowing Fungal Forest", "Those glowing structures may be biological. Keep your distance so we don't introduce Earth microbes into an unknown environment."),
        30: ("Obsidian Lava Fields", "Thermal imaging reveals hazards better than visible light. I've marked a safe route for the rover."),
        31: ("Ocean Observatory", "The sea platform must adjust its height with the tides. Let's exchange data with the station's weather system first."),
        32: ("Rose Crystal Valley", "Crystal shapes and spectra offer clues to how they formed. Don't just pick the shiniest samples."),
        33: ("Lost Observatory", "The building aligns with a particular patch of sky. Comparing star positions may reveal which era it recorded."),
        34: ("Waterfall Fjord", "Flowing water is reshaping the canyon. Map the terrain and current speeds before choosing a safe landing site."),
        35: ("Red Soil Outpost", "Check the solar panels for dust first. Even an advanced base needs someone to look after its power supply."),
        36: ("Basalt Lake", "Rock columns often form as cooling rock contracts. This landscape may preserve a record of ancient volcanic activity."),
        37: ("City Above the Clouds", "Buoyancy and control systems keep these living spaces afloat. The platforms must adjust when air pressure changes."),
        38: ("Moondust Mine", "Fine lunar dust wears down joints. Follow decontamination procedures before reentry to protect your suit seals."),
        39: ("Starlit Rainforest", "An unfamiliar plant's appearance can't tell us whether it's safe. Keep your helmet closed and let the instruments analyze the air."),
        40: ("Pink Salt Shore", "Minerals or microbes may give this salt lake its color. We'll need samples to tell which."),
        41: ("Frostland Hot Springs", "Ice beside hot springs suggests a heat source underground. The edges may be fragile, so don't get too close."),
        42: ("Shattered Moon Shore", "That belt of lunar debris changes the night sky and may pose an impact risk. Keep the radar on watch tonight."),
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
                    text "Distance [distance] ly" size 15 color "#c9dbe9"
                hbox:
                    spacing 24
                    text "Funds [money]" size 16
                    text "Power [power]" size 16 color ("#ffb0ae" if power < 1000 else "#c6f6ff")
                    text "Hull [ship]" size 16 color ("#ffb0ae" if ship < 30 else "#c6f6ff")
                    text "Health [hp]" size 16
                    text "Income +[add_money]" size 16
        add Solid("#4bd6e0", xsize=800, ysize=1) ypos 66

screen quick_flight_controls():
    hbox:
        xalign .97
        ypos 408
        spacing 8
        textbutton "Skip" action Skip() text_size 13
        textbutton "Auto" action Preference("auto-forward", "toggle") text_size 13
        textbutton "Save" action ShowMenu("save") text_size 13
        textbutton "Settings" action ShowMenu("preferences") text_size 13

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
            text "EVACUATION / FINAL LOG ENTRY" size 24 color "#8ae6f3"
            text "Drag a crewmate to Earth on the right to board the escape pod." size 18
    text "EMMA" xpos 125 ypos 266 size 16 color "#9ff6dc"
    text "MARY" xpos 225 ypos 266 size 16 color "#cfc8ff"
    text "SELENA" xpos 122 ypos 466 size 16 color "#ffe4a0"
    text "JAMY" xpos 225 ypos 466 size 16 color "#e4c1ef"
    text "Earth / Escape Pod Destination" xpos 455 ypos 335 size 20 color "#92e3f3"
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
