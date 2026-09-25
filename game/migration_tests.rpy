# Run with Ren'Py 8.5.3: renpy.exe Star_Pilot test migration_smoke
testcase migration_smoke:
    assert screen "main_menu"
    $ _test.screenshot_directory = config.basedir + "/migration/screenshots"
    screenshot "main_menu.png"
    run ShowMenu("preferences")
    assert screen "preferences"
    run Return()
    run Start()
    assert eval all(renpy.image_size(f)[0] > 0 for f in renpy.list_files() if f.startswith("images/"))
    advance
    screenshot "dialogue.png"
    advance until screen "input"
    type "Simon"
    keysym "K_RETURN"
    advance until screen "input"
    type "2011"
    keysym "K_RETURN"
    advance until screen "choice"
    assert eval (iname == "Simon" and hp == 80)
    click "Go to the captain's quarters"
    advance until screen "choice"
    run ShowMenu("save")
    assert screen "save"
    run FileSave(1, confirm=False)
    run Return()
    run ShowMenu("load")
    assert screen "load"
    run FileLoad(1, confirm=False)
    assert screen "choice"
    run Jump("send_detective")
    advance until screen "send_detective_screen"
    drag pos (120, 130) to pos (470, 170)
    assert eval (detective == "Emma" and earth == "Earth")
    run MainMenu(confirm=False)
    assert screen "main_menu"

testsuite global:
    teardown:
        exit
