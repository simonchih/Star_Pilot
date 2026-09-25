# This file is in the public domain. Feel free to modify it as a basis
# for your own screens.

##############################################################################
# Say
#
# Screen that's used to display adv-mode dialogue.
# http://www.renpy.org/doc/html/screen_special.html#say

screen say(who, what, side_image=None, two_window=False):
    use flight_hud
    window:
        id "window"
        vbox:
            spacing 7
            if who:
                text who id "who"
            text what id "what"
    if side_image or Display_Status:
        add Solid("#4ad4e6", xsize=800, ysize=2) ypos 442
    if side_image:
        add side_image xpos 22 yalign 1.0
    if side_image or Display_Status:
        use quick_flight_controls


##############################################################################
# Choice
#
# Screen that's used to display in-game menus.
# http://www.renpy.org/doc/html/screen_special.html#choice

screen choice(items):
    use flight_hud
    frame:
        background Solid("#061525ed")
        xalign .5
        yalign .55
        xsize 630
        padding (18, 16)
        vbox:
            spacing 8
            text "Your orders, Captain?" size 18 color "#76dfed"
            for item in items:
                if item.action:
                    textbutton item.caption:
                        action item.action
                        xfill True
                        text_size 20
                else:
                    text item.caption size 19


init -2 python:
    config.narrator_menu = True
    
    style.menu_window.set_parent(style.default)
    style.menu_choice.set_parent(style.button_text)
    style.menu_choice.clear()
    style.menu_choice_button.set_parent(style.button)
    style.menu_choice_button.xminimum = int(config.screen_width * 0.75)
    style.menu_choice_button.xmaximum = int(config.screen_width * 0.75)


##############################################################################
# Input
#
# Screen that's used to display renpy.input()
# http://www.renpy.org/doc/html/screen_special.html#input

screen input(prompt):

    window:
        has vbox

        text prompt
        input id "input"

        
##############################################################################
# Nvl
#
# Screen used for nvl-mode dialogue and menus.
# http://www.renpy.org/doc/html/screen_special.html#nvl

screen nvl(dialogue, items=None):

    window:
        style "nvl_window"

        has vbox:
            style "nvl_vbox"

        # Display dialogue.
        for entry in dialogue:
            window:
                id entry.window_id

                has hbox:
                    spacing 10

                if entry.who is not None:
                    text entry.who id entry.who_id

                text entry.what id entry.what_id

        # Display a menu, if given.
        if items:

            vbox:
                id "menu"

                for item in items:

                    if item.action:

                        button:
                            style "nvl_menu_choice_button"
                            action item.action

                            text item.caption style "nvl_menu_choice"

                    else:

                        text item.caption style "nvl_dialogue"

    add SideImage() xalign 0.0 yalign 1.0
        
##############################################################################
# Main Menu 
#
# Screen that's used to display the main menu, when Ren'Py first starts
# http://www.renpy.org/doc/html/screen_special.html#main-menu

screen main_menu():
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
            text "STAR\nPILOT 2" size 51 bold True color "#f3faff"
            text "The Journey Home" size 19 color "#a8daee"
            null height 15
            textbutton "Start Game" action Start() xfill True
            textbutton "Load Game" action ShowMenu("load") xfill True
            textbutton "Preferences" action ShowMenu("preferences") xfill True
            textbutton "Credits & Assets" action ShowMenu("source") xfill True
            textbutton "Quit" action Quit(confirm=True) xfill True
    text "Explore uncharted space. Bring your crew home safely." xpos 26 ypos 557 size 17 color "#c5e8f4"


init -2 python:

    # Make all the main menu buttons be the same size.
    style.mm_button.size_group = "mm"


##############################################################################
# Navigation
#
# Screen that's included in other screens to display the game menu
# navigation and background.
# http://www.renpy.org/doc/html/screen_special.html#navigation
screen navigation():

    # The background of the game menu.
    window:
        style "gm_root"

    # The various buttons.
    frame:
        style_group "gm_nav"
        xalign .98
        yalign .98
        
        has vbox

        textbutton _("Return") action Return()
        textbutton _("Preferences") action ShowMenu("preferences")
        textbutton _("Save Game") action ShowMenu("save")
        textbutton _("Load Game") action ShowMenu("load")
        textbutton _("Main Menu") action MainMenu()
        #textbutton _("Help") action Help()
        textbutton _("Quit") action Quit()

init -2 python:
    style.gm_nav_button.size_group = "gm_nav"
    

##############################################################################
# Save, Load
#
# Screens that allow the user to save and load the game.
# http://www.renpy.org/doc/html/screen_special.html#save
# http://www.renpy.org/doc/html/screen_special.html#load

# Since saving and loading are so similar, we combine them into
# a single screen, file_picker. We then use the file_picker screen
# from simple load and save screens.
    
screen file_picker():

    frame:
        style "file_picker_frame"

        has vbox

        # The buttons at the top allow the user to pick a
        # page of files.
        hbox:
            style_group "file_picker_nav"
            
            textbutton _("Previous"):
                action FilePagePrevious()

            textbutton _("Auto"):
                action FilePage("auto")

            for i in range(1, 9):
                textbutton str(i):
                    action FilePage(i)
                    
            textbutton _("Next"):
                action FilePageNext()

        $ columns = 2
        $ rows = 5
                
        # Display a grid of file slots.
        grid columns rows:
            transpose True
            xfill True
            style_group "file_picker"
            
            # Display ten file slots, numbered 1 - 10.
            for i in range(1, columns * rows + 1):

                # Each file slot is a button.
                button:
                    action FileAction(i)
                    xfill True

                    has hbox

                    # Add the screenshot.
                    add FileScreenshot(i)
                    
                    # Format the description, and add it as text.
                    $ description = "% 2s. %s\n%s" % (
                        FileSlotName(i, columns * rows),
                        FileTime(i, empty=_("Empty Slot.")),
                        FileSaveName(i))

                    text description

                    key "save_delete" action FileDelete(i)
                    
                    
screen save():

    # This ensures that any other menu screen is replaced.
    tag menu

    use navigation
    use file_picker
    
screen load():

    # This ensures that any other menu screen is replaced.
    tag menu

    use navigation
    use file_picker

init -2 python:
    style.file_picker_frame = Style(style.menu_frame)

    style.file_picker_nav_button = Style(style.small_button)
    style.file_picker_nav_button_text = Style(style.small_button_text)

    style.file_picker_button = Style(style.large_button)
    style.file_picker_text = Style(style.large_button_text)

    
#
screen source():
    tag menu
    add Transform("images/bgstar.jpg", xysize=(800, 600))
    frame:
        xalign .5
        yalign .5
        xsize 700
        padding (26, 24)
        vbox:
            spacing 14
            text "STAR PILOT 2 / CREDITS & ASSETS" size 25 color "#8ae7f3"
            text "Original game: FIC\nSci-fi comic edition: four human women, matching spacesuits, and all-new planetary art." size 19
            text "Original character art: Girl Standing Sprites\n(http://ngmyu.com/files/mt03.htm)"
            text "Visual assets generated with AI and integrated for this edition.\nOriginal music retained: HAL MIDI (halmidi.com)." size 19
            text "Real astronomy meets fictional adventure. Wormhole travel, energy values, and alien civilizations are game concepts." size 18
            text "Astronomy references: NASA Science / Black Holes, Exoplanets." size 16
            textbutton "Return" action Return() xalign 1.0


##############################################################################
# Preferences
#
# Screen that allows the user to change the preferences.
# http://www.renpy.org/doc/html/screen_special.html#prefereces
    
screen preferences():

    tag menu

    # Include the navigation.
    use navigation

    # Put the navigation columns in a three-wide grid.
    grid 3 1:
        style_group "prefs"
        xfill True

        # The left column.
        vbox:
            frame:
                style_group "pref"
                has vbox

                label _("Display")
                textbutton _("Window") action Preference("display", "window")
                textbutton _("Fullscreen") action Preference("display", "fullscreen")

            frame:
                style_group "pref"
                has vbox

                label _("Transitions")
                textbutton _("All") action Preference("transitions", "all")
                textbutton _("None") action Preference("transitions", "none")

            frame:
                style_group "pref"
                has vbox

                label _("Text Speed")
                bar value Preference("text speed")

            frame:
                style_group "pref"
                has vbox

                textbutton "Reduce Flashes" action ToggleVariable("reduced_fx")

        vbox:
            frame:
                style_group "pref"
                has vbox

                label _("Skip")
                textbutton _("Seen Messages") action Preference("skip", "seen")
                textbutton _("All Messages") action Preference("skip", "all")

            frame:
                style_group "pref"
                has vbox

                textbutton _("Begin Skipping") action Skip()

            frame:
                style_group "pref"
                has vbox

                label _("After Choices")
                textbutton _("Stop Skipping") action Preference("after choices", "stop")
                textbutton _("Keep Skipping") action Preference("after choices", "skip")

            frame:
                style_group "pref"
                has vbox

                label _("Auto-Forward Time")
                bar value Preference("auto-forward time")

        vbox:
            frame:
                style_group "pref"
                has vbox

                label _("Music Volume")
                bar value Preference("music volume")

            frame:
                style_group "pref"
                has vbox

                label _("Sound Volume")
                bar value Preference("sound volume")

                if config.sample_sound:
                    textbutton "Test":
                        action Play("sound", config.sample_sound)
                        style "soundtest_button"

            frame:
                style_group "pref"
                has vbox

                label _("Voice Volume")
                bar value Preference("voice volume")

                if config.sample_voice:
                    textbutton "Test":
                        action Play("voice", config.sample_voice)
                        style "soundtest_button"

init -2 python:
    style.pref_frame.xfill = True
    style.pref_frame.xmargin = 5
    style.pref_frame.top_margin = 5

    style.pref_vbox.xfill = True

    style.pref_button.size_group = "pref"
    style.pref_button.xalign = 1.0

    style.pref_slider.xmaximum = 192
    style.pref_slider.xalign = 1.0

    style.soundtest_button.xalign = 1.0


##############################################################################
# Yes/No Prompt
#
# Screen that asks the user a yes or no question.
# http://www.renpy.org/doc/html/screen_special.html#yesno-prompt
    
screen confirm(message, yes_action, no_action):

    modal True

    window:
        style "gm_root"

    frame:
        style_group "yesno"

        xfill True
        xmargin .05
        ypos .1
        yanchor 0
        ypadding .05
        
        has vbox:
            xalign .5
            yalign .5
            spacing 30
            
        label _(message):
            xalign 0.5

        hbox:
            xalign 0.5
            spacing 100
            
            textbutton _("Yes") action yes_action
            textbutton _("No") action no_action


init -2 python:    
    style.yesno_button.size_group = "yesno"
    style.yesno_label_text.text_align = 0.5
