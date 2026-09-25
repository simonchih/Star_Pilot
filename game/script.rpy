# You can place the script of your game in this file.

# Declare images below this line, using the image statement.
# eg. image eileen happy = "eileen_happy.png"

# Declare characters used by this game
default show_button_game_menu = False
default Display_Status = False
default iname = "Simon"
define captain = Character("iname", dynamic=True)

#define e = Character('Emma', color="#c8ffc8")
define e = Character('Emma', color="#c8ffc8",
    window_left_padding=192, show_side_image=crew_portrait("images/c1.png"))
define e1 = Character('Emma', color="#c8ffc8",
    window_left_padding=192, show_side_image=crew_portrait("images/c1.png"))
#define m = Character('Mary', color="f55645")
define m = Character('Mary', color="f55645",
    window_left_padding=192, show_side_image=crew_portrait("images/c2.png"))
#define s  = Character('Selena', color = "8fc88f")
define s  = Character('Selena', color = "8fc88f",
     window_left_padding=192, show_side_image=crew_portrait("images/c3.png"))
#define j = Character('Jamy', color = "1393ec")
define j = Character('Jamy', color = "1393ec",
    window_left_padding=192, show_side_image=crew_portrait("images/c4.png"))

init:
    $ style.default.font = "DejaVuSans.ttf"
    $ style.default.language = "western"

init python:
    import string
    # Give us some space on the right side of the screen.
    style.window.right_padding = 100
    
    class StarField(object):

        def __init__(self):

            self.sm = SpriteManager(update=self.update)

            # A list of (sprite, starting-x, speed).
            self.stars = [ ]

            # Note: We store the displayable in a variable here.
            # That's important - it means that all of the stars at
            # a given speed have the same displayable. We render that
            # displayable once, and cache the result.

            d = Transform(Transform("images/star.png", xysize=(50, 50)), zoom=.02)
            for i in range(0, 50):
                self.add(d, 20)

            d = Transform(Transform("images/star.png", xysize=(50, 50)), zoom=.025)
            for i in range(0, 25):
                self.add(d, 80)

            d = Transform(Transform("images/star.png", xysize=(50, 50)), zoom=.05)
            for i in range(0, 25):
                self.add(d, 160)

            d = Transform(Transform("images/star.png", xysize=(50, 50)), zoom=.075)
            for i in range(0, 25):
                self.add(d, 320)

            d = Transform(Transform("images/star.png", xysize=(50, 50)), zoom=.1)
            for i in range(0, 25):
                self.add(d, 640)

            d = Transform(Transform("images/star.png", xysize=(50, 50)), zoom=.125)
            for i in range(0, 25):
                self.add(d, 1280)
            
        def add(self, d, speed):
            s = self.sm.create(d)

            start = renpy.random.randint(0, 840)
            s.y = renpy.random.randint(0, 600)

            self.stars.append((s, start, speed))
            
        def update(self, st):
            for s, start, speed in self.stars:
                s.x = (start + speed * st) % 840 - 20

            return 0
    
    def detective_dragged(drags, drop):

        if not drop:
            return

        store.detective = drags[0].drag_name
        store.earth = drop.drag_name

        return True
        
    def toggle_skipping():
        config.skipping = not config.skipping

    #show_button_game_menu = True

    def button_game_menu():
        
        if show_button_game_menu:

            # to save typing
            ccinc = renpy.curried_call_in_new_context

            ui.vbox(xpos=0.99, ypos=0.98, xanchor='right', yanchor='bottom')
            ui.textbutton("Skip", clicked=toggle_skipping, xminimum=80)
            ui.close()


    config.window_overlay_functions.append(button_game_menu)
    #import random
    def Random_Name(l, n):
        name =''
        first=['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
        m=['a','ai','ao','au','e','ea','i','ie','io','o','oo','u','ua']
        s=['b','c','d','f','g','h','j','k','l','m','n','p','q','r','s','t','v','w','x','y','z']
        num = ['0','1','2','3','4','5','6','7','8','9']
        name = renpy.random.choice(first)
        if name == 'a' or name == 'e' or name == 'i' or name == 'o' or name == 'u':
            v = renpy.random.choice(s)
            name +=v
        while l > 0:
            v = renpy.random.choice(m)
            name += v
            v = renpy.random.choice(s)
            name += v
            l = l - 1
        if(n == True):
                name += ' '
                v = renpy.random.choice(num)
                name += v
        return name

    def Random_Food():
        f = ['scallion', 'teriyaki', 'tomato', 'shrimp', 'braised', 'mixed', 'Thai-style', 'Japanese-style', 'Korean-style', 'hot-and-sour', 'Chinese-style', 'oyster sauce', 'curry', 'sesame oil', 'garlic and scallion', 'chili oil', 'Taiwanese-style', 'soft egg', '']
        m = ['beef', 'beef brisket', 'beef offal', 'steak', 'beef short rib', 'chicken', 'chicken cutlet', 'pork', 'pork chop', 'pork trotter', 'lamb', 'lamb chop', 'pan-fried fish', 'salmon', 'fish fillet', 'char siu', 'duck', 'goose', 'snake', 'frog', 'spare rib', 'venison', 'venison steak', 'braised pork']
        l = ['rice', 'noodles', 'glass noodles', 'vermicelli', 'sandwich', 'rice noodles', 'burger', 'hot pot']
        return ' '.join(part for part in (renpy.random.choice(f), renpy.random.choice(m), renpy.random.choice(l)) if part)
        
image bg universe = Transform("images/u1.jpg", xysize=(800, 600))
image bg p1 = Transform("images/p1.jpg", xysize=(800, 600))
image bg p2 = Transform("images/p2.jpg", xysize=(800, 600))
image bg p3 = Transform("images/p3.jpg", xysize=(800, 600))
image bg p4 = Transform("images/p4.jpg", xysize=(800, 600))
image bg p5 = Transform("images/p5.jpg", xysize=(800, 600))
image bg p6 = Transform("images/p6.jpeg", xysize=(800, 600))
image bg p7 = Transform("images/p7.jpg", xysize=(800, 600))
image bg p8 = Transform("images/p8.jpg", xysize=(800, 600))
image bg p9 = Transform("images/p9.jpg", xysize=(800, 600))
image bg p10 = Transform("images/p10.jpg", xysize=(800, 600))
image bg p11 = Transform("images/p11.jpg", xysize=(800, 600))
image bg p12 = Transform("images/p12.jpg", xysize=(800, 600))
image bg p13 = Transform("images/p13.jpg", xysize=(800, 600))
image bg earth = Transform("images/earth.jpg", xysize=(800, 600))
image bg zerg  = Transform("images/zerg.jpg", xysize=(800, 600))
image bg zerg2 = Transform("images/zerg2.png", xysize=(800, 600))
image bg blackh = Transform("images/blackh.png", xysize=(800, 600))
image bg casino = Transform("images/casino.png", xysize=(800, 600))
image bg ap1  = Transform("images/ap1.png", xysize=(800, 600))
image bg ap2  = Transform("images/ap2.png", xysize=(800, 600))
image bg ap3  = Transform("images/ap3.png", xysize=(800, 600))
image bg ap4  = Transform("images/ap4.png", xysize=(800, 600))
image bg ap5  = Transform("images/ap5.png", xysize=(800, 600))
image bg ap6  = Transform("images/ap6.png", xysize=(800, 600))
image bg ap7  = Transform("images/ap7.png", xysize=(800, 600))
image bg ap8  = Transform("images/ap8.png", xysize=(800, 600))
image bg ap9  = Transform("images/ap9.png", xysize=(800, 600))
image bg ap10  = Transform("images/ap10.png", xysize=(800, 600))
image bg ap11  = Transform("images/ap11.png", xysize=(800, 600))
image bg ap12  = Transform("images/ap12.png", xysize=(800, 600))
image bg ap13  = Transform("images/ap13.png", xysize=(800, 600))
image bg ap14  = Transform("images/ap14.png", xysize=(800, 600))
image bg ap15  = Transform("images/ap15.png", xysize=(800, 600))
image bg ap16  = Transform("images/ap16.png", xysize=(800, 600))
image bg ap17  = Transform("images/ap17.png", xysize=(800, 600))
image bg ac1   = Transform("images/ac1.png", xysize=(800, 600))
image bg ac2   = Transform("images/ac2.png", xysize=(800, 600))
image bg ac3   = Transform("images/ac3.png", xysize=(800, 600))
image girl1 all= crew_sprite("images/chara1AL.png")
image girl1 normal= crew_sprite("images/chara1BU0.png")
image girl1 angry= crew_sprite("images/chara1BU1.png")
image girl1 sad= crew_sprite("images/chara1BU2.png")
image girl1 happy= crew_sprite("images/chara1BU3.png")
image girl2 normal = crew_sprite("images/chara2BU.png")
image girl2 all= crew_sprite("images/chara2AL.png")
image girl3 normal= crew_sprite("images/chara3BU.png")
image girl3 all= crew_sprite("images/chara3AL.png")
image girl4 normal= crew_sprite("images/chara4BU.png")
image girl4 all= crew_sprite("images/chara4AL.png")

# The game starts here.
label start:
    python:
        hp = 100
        ship = 150
        money = 15000
        power =10000
        add_money = 0
        distance = 0
        first = True
        store_oil = True
        pbuy = False
        first_r23 = True
        first_r24 = True
        first_r25 = True
        Display_Status = False
        status = 'MONEY=%d, POWER=%d, SHIP=%d, HP=%d, INCOME=%d' % (money, power, ship, hp, add_money)
    play music "hf07.mp3"
    scene bg universe
    with sector_dissolve
    $ discovered_worlds = set()
    $ sector_title = "Deep Space Route"
    $ show_button_game_menu = False #For debug only
label first_time:
    $ p = ""
    $ year = renpy.random.randint(10000, 90000)
    centered "The year is [year] AD. Somewhere in the vastness of space..."
    $ shipname = Random_Name(1, True)
    e1 "Welcome aboard the [shipname]! I'm your quartermaster. You've just woken from cryosleep, Captain. Keep warm!"
    e1 "Suit seals and oxygen circulation are normal. The cyan lights mean life support is online. We'll get home together."
    e1 "Captain, do you remember your name?"
    $ iname = renpy.input("Enter a name:") or "Simon"
    show girl1 happy at right
    captain "Of course I remember. My name is [iname], thank you."
    hide girl1 happy
    e1 "One more question, Captain. Do you know what year it is?"
    $ iyear = renpy.input("Enter the year (AD):", allow="0123456789", length=5) or "2011"
    $ iyear = int(iyear)
    $ Display_Status = True
    if iyear == year:
        e1 "However you knew that, your memory is spot on, Captain."
    else:
        show girl1 sad at right
        e "Not quite. It's actually [year] AD."
        $ hp -= 20
        " HP = [hp] (-20)"
        hide girl1 sad
    e "If you have any more questions, Captain, our training officer can help."
    menu:
        "Talk to the training officer":
            show girl4 normal
            j "I'm Jamy, your training officer."
            j "First things first: our mission aboard the [shipname] is to return to Earth."
            j "We're seeking a jump window to Earth. This ship's wormhole drive is science fiction, not a proven means of travel."
            j "But finding a natural wormhole to Earth is less likely than winning the lottery."
            j "That's why we need to collect 60,000 POWER to open a wormhole ourselves."
            j "Our crew consists of Emma, Selena, Mary, and me, Jamy."
            j "Selena is our first officer, and Mary is our chef."
            j "Any other questions, Captain?"
            menu:
                "What can our spacesuits do?":
                    j "Our matching EVA suits have white protective armor, flexible navy joints, and helmets with circulating oxygen."
                    j "Your wrist display tracks oxygen and radiation. A beautiful planet may have unbreathable air. Keep your visor shut until we've checked."
                "Rename the ship":
                    $ shipname = renpy.input("Enter a name:") or "Enterprise"
                    captain "Our ship is now called the [shipname]."
                "That's all, thank you":
                    pass
            hide girl4 normal
        "Go to the captain's quarters":
            pass
label major:
    if power >= 60000:
        show girl3 normal at right
        show girl1 happy at left
        s "Shall we use our power to open a wormhole to Earth?"
        menu:
            "Yes":
                $ n = 'earth'
                play music "h55.mp3"
                jump find_star
            "No":
                hide girl1 happy
                hide girl3 normal                
    python:
        #n = ""
        n = Random_Name(2, False) +' ' + Random_Name(2, True)
        if p.find(n) != -1:
            n = 'earth'
        p = p + ',' + n
        
    if n != 'earth':
        jump random_bg
    else:
        e "After all this traveling, we've finally found a wormhole to Earth!"
label find_star:    
    if n == 'earth':
        scene bg earth
        $ sector_title = "Earth / Homecoming"
        play sound "audio/warp.wav"
        with (sector_dissolve if reduced_fx else jump_flash)
        e "Earth. We're home. Blue oceans and white clouds... This time, the star charts and spectral readings both confirm it."
        show girl1 all at left
        e "Congratulations, Captain [iname]!"
        show girl2 all
        m "Captain [iname], let's have dinner together once we're back."
        show girl3 all at right
        s "Thank you for getting us through this, Captain [iname]."
        hide girl1 all
        show girl4 all at left
        j "[iname], I love you."
        scene black
        show expression (StarField().sm) as starfield   
        play sound "audio/alert.wav"
        with (sector_dissolve if reduced_fx else alert_flash)
        "An alarm shatters the silence on the bridge. Structural damage from the jump is spreading. The escape pod activates its emergency sequence."
        s "Captain, it's an emergency! We have to evacuate, but the escape pod only holds one person."
        s "Who will you choose to escape?"
        hide girl2 all
        hide girl3 all
        hide girl4 all
        menu:
            "Save myself":
                $ i = renpy.random.choice([0,1])
                if i == 0:
                    jump end
                else:
                    show girl1 angry
                    e "Captain, what did you just say?!"
                    "Chaos erupts as everyone fights for the escape pod. No one will back down!"
                    $ ship = 0
                    "SHIP = [ship]"
                    jump end
            "Sacrifice myself to save a crewmate":
                jump special
    else:
        if r in sector_records:
            $ sector_title = sector_records[r][0]
            show screen sector_scan
            e "We've discovered [n]. We're provisionally naming this region [sector_title]."
            if r not in discovered_worlds:
                $ discovered_worlds.add(r)
                $ survey_note = sector_records[r][1]
                j "[survey_note]"
        else:
            e "We've discovered [n]."
        #e "[p]" 
    menu:
        "Prepare to land":
            $ pmoney = renpy.random.choice([1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000])
            show girl3 normal at right
            s "Approaching [n]. The lander or observation platform is ready. Finish the environmental scan before opening the hatch."
            hide girl3 normal
            jump onp
        "Continue the voyage":
            jump major
label end:
    "We traveled [distance] light-years..."
    if money <= 0:
        show girl1 angry at right
        e "Captain, we're so broke we'll have to sell the [shipname]."
        "GAME OVER"
    elif ship <= 0:
        show girl1 sad at right
        e "Captain, the [shipname] can't hold together any longer..."
        "GAME OVER"
    elif power <= 0:
        show girl1 angry at right
        e "Captain, you should have watched our power reserves. Now we're stranded in space with nowhere to go."
        "GAME OVER"
    else:
        "Created by FIC"
        "THE END"
    return

label onp:
         menu:
             "Visit the kitchen":
                 jump kitchen
             "Prospect for energy" if store_oil == True:
                 if hp < 20 or money < 2000:
                     e "We don't have enough health or money for that."
                     " HP = [hp], MONEY = [money]. (HP<20 or MONEY<2000)"
                     jump onp
                 elif store_oil == False:
                     show girl1 sad
                     e "There's no usable energy left on this planet."
                     hide girl1 sad
                     jump onp
                 else:
                     python:
                         hp -= 20
                         money -= 2000
                         i = renpy.random.choice([0,0,100,200,300,400,500,600,700,800,900,1000])
                     if i == 0:
                         $ store_oil = False
                         show girl1 normal at right
                         e "Survey complete. This planet has no more of the energy resources we need."
                         hide girl1 normal
                     else:
                         $ power += i
                         e "We've found [i] units of energy."
                         " POWER = [power] (+[i]), MONEY = [money] (-2000), HP = [hp] (-20)"
                     jump onp
             "Take shore leave" if money >= 1500:
                 if money < 1500:
                     show girl1 normal at right
                     e "We can't afford shore leave."
                     hide girl1 normal
                 else:
                     python:
                         money -= 1500
                         hp = 100
                     " HP = [hp], MONEY = [money] (-1500)"
                 jump onp
             "Buy operating rights" if pbuy == False:
                 if money < pmoney:
                     show girl1 sad at right
                     e "We can't afford that purchase."
                     hide girl1 sad
                 elif pbuy:
                     pass #shouldn't execute
                 else:
                     python:
                         money -= pmoney
                         pmoney_t = pmoney // 20
                         add_money += pmoney_t                         
                         pbuy = True
                     " MONEY = [money] (-[pmoney]), INCOME = [add_money] (+[pmoney_t])"
                 jump onp
             "Depart for space" if power >= 500:
                 $ power -= 500
                 " POWER = [power] (-500)"
                 $ store_oil = True
                 $ pbuy = False
                 jump major
             "Self-destruct" if power < 500:
                 $ ship = 0
                 " SHIP = [ship]"
                 jump end
    
label random_bg:
    $ distance += 1
    $ r = renpy.random.choice([1, 2,3, 4, 5, 6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42])
    $money += add_money
    $ sector_title = sector_records.get(r, ("Deep Space Encounter", ""))[0]

label resolve_sector:
    
    hide girl1 normal
    hide girl1 angry
    hide girl1 sad
    hide girl1 happy
    hide girl2 normal
    hide girl3 normal
    hide girl4 normal
    
    " Operating income，MONEY = [money] (+[add_money])"
    if r == 1:
        scene bg p1
        with sector_dissolve
    if r == 2:
        scene bg p2
        with sector_dissolve
    if r == 3:
        scene bg p3
        with sector_dissolve
        if first:
            captain "It's Earth! We can finally go home!"
            e "That's not Earth. It's just a terrestrial planet..."
            $ first = False
    if r == 4:
        scene bg p4
        with sector_dissolve
    if r == 5:
        scene bg p5
        with sector_dissolve
    if r == 6:
        scene bg p6
        with sector_dissolve
    if r == 7:
        scene bg p7
        with sector_dissolve
    if r == 8:
        scene bg p8
        with sector_dissolve
    if r == 9:
        scene bg p9
        with sector_dissolve
    if r == 10:
        scene bg p10
        with sector_dissolve
    if r == 11:
        scene bg p11
        with sector_dissolve
    if r == 12:
        scene bg p12
        with sector_dissolve
    if r == 13:
        scene bg p13
        with sector_dissolve
    if r == 14:
        scene bg casino
        with sector_dissolve
        show girl3 normal at right
        s "Congratulations! You've qualified for an interstellar wager!"
        s "You could win 10,000 credits... or lose 10,000."
        s "Care to join, Captain?"
        hide girl3 normal
        menu:
            "Count me in!":
                $ i = renpy.random.choice([1,2])
                if i == 1:
                    $ money += 10000
                    " MONEY = [money] (+10000)"
                else:
                    $ money -= 10000
                    " MONEY = [money] (-10000)"
                    if money < 0:
                        jump end
                jump random_bg
            "Maybe next time":
                jump random_bg
    if r == 15:
        scene bg zerg
        play sound "audio/alert.wav"
        with (sector_dissolve if reduced_fx else alert_flash)
        show girl1 sad at right
        e "A swarm of aliens is attacking!"
        hide girl1 sad
        $ i = renpy.random.choice([1,2])
        if i == 1:
            $ ship -= 10
            " SHIP = [ship] (-10)"
            if ship <= 0:
                jump end
            else:
                jump random_bg
        else :
            show girl1 happy at right
            e "Good news, Captain. All clear!"
            hide girl1 happy
            jump random_bg
    if r == 16:
        show girl1 normal at right
        e "Prices have gone up. Our expenses have skyrocketed."
        hide girl1 normal
        $ i = renpy.random.choice([-2000,-1500,-1000,-500])
        $ money += i
        $ mmoney = " MONEY = %d (%d)" % (money, i)
        "[mmoney]"
        if money < 0:
            jump end
        jump random_bg
    if r == 17:
        show girl1 happy at right
        e "A mysterious benefactor has sent us some money."
        hide girl1 happy
        $ i = renpy.random.choice([2000,1500,1000,500])
        $ money += i
        $ mmoney = " MONEY = %d (+%d)" % (money, i)
        "[mmoney]"
        jump random_bg
    if r == 18:
        show girl1 sad
        e "Oh no! An impact ruptured our energy tank..."
        hide girl1 sad
        $ i = renpy.random.choice([-1000, -750, -500, -250])
        $ power += i
        $ mpower = " POWER = %d (%d)" % (power, i)
        "[mpower]"
        if power < 0:
            jump end
        jump random_bg
    if r == 19:
        scene bg ac1
        with sector_dissolve
        show girl1 happy
        e "We've collected energy drifting through space."
        hide girl1 happy
        $  i = renpy.random.choice([1000, 750, 500, 250])
        $ power += i
        $ mpower = " POWER = %d (+%d)" % (power, i)
        "[mpower]"
        jump random_bg
    if r == 20:
        scene bg ac3
        with sector_dissolve
        show girl3 normal at right
        s "We're passing through an asteroid belt."
        hide girl3 normal
        python:
            i = renpy.random.choice([0, -5, -10, -15])
            ship += i
            mship = " SHIP = %d (%d)" % (ship, i)
        if i == 0:
            show girl3 normal
            e "All clear, Captain."
            hide girl3 normal
        else:
            "[mship]"
            if ship <= 0:
                jump end
        jump random_bg
    if r == 21:
        scene bg ac2
        with sector_dissolve
        if money < 5000 :
            $ ship += 5
            e "We've found some abandoned equipment we can salvage."
            " SHIP = [ship] (+5)"
        else :
            e "Someone is selling hull sections. Shall we buy them? (SHIP +50, MONEY -5000)"
            menu:
                "Buy":
                    python:
                        money -= 5000
                        ship += 50
                    " SHIP = [ship] (+50), MONEY = [money] (-5000)"
                "Don't buy":
                    pass
        jump random_bg
    if r == 22:
        if money < 30000 and first_r24 == False:
            show girl1 happy
            e "We've earned a hefty reward for helping catch an interstellar financial hacker."
            hide girl1 happy
            $ money += 20000
            " MONEY = [money] (+20000)"
        elif money < 30000:
            show girl1 happy at right
            e "The tax office has sent us a refund."
            hide girl1 happy
            $ money += 2000
            " MONEY = [money] (+2000)"
        else:
            show girl3 normal at right
            s "Captain, shall we spend 30,000 credits upgrading the [shipname]? She'll be as good as new."
            menu:
                "Yes":
                    python:
                        ship += 150
                        money -= 30000
                    " MONEY = [money] (-30000), SHIP = [ship] (+150) "
                "No":
                    pass
        jump random_bg
    if r == 23:
        if first_r23:
            show girl1 sad at right
            e "I'm worried the Alien Overlord might come after us someday..."
            captain "The Alien Overlord? What's that?"
            show girl4 normal at left
            j "The Alien Overlord rules the aliens. It can destroy anything in the universe."
            hide girl1 sad
            hide girl4 normal
            $ first_r23 = False
            jump random_bg 
        else:
            scene bg zerg2
            play sound "audio/alert.wav"
            with (sector_dissolve if reduced_fx else alert_flash)
            show girl1 sad at right
            e "The Alien Overlord is attacking!"
            $ i = renpy.random.choice([1,2])
            hide girl1 sad
            if i == 1:
                $ ship -= 25
                " SHIP = [ship] (-25)"
                if ship <= 0:
                    jump end
            elif i == 2:
                $ ship -= 50
                " SHIP = [ship] (-50)"
                if ship <= 0:
                    jump end
            jump random_bg
    if r == 24:
        if first_r24:
            show girl1 sad at left
            e "We'd be in serious trouble if an interstellar financial hacker broke into our systems..."
            captain "An interstellar financial hacker? Sounds formidable. What do they do?"
            show girl4 normal at right
            j "They specialize in cracking financial security. They steal a fortune from their victims and leave them with a mountain of bills."
            hide girl1 sad
            hide girl4 normal
            $ first_r24 = False
            jump random_bg
        else:
            show girl1 sad
            e "Bad news! An interstellar financial hacker has breached our systems!"
            hide girl1 sad
            $ i = renpy.random.choice([1,2])
            if i == 1:
                $ money -= 5000
                "MONEY = [money] (-5000)"
                if money < 0:
                    jump end
            elif i == 2:
                $ money -= 10000
                "MONEY = [money] (-10000)"
                if money < 0:
                    jump end
            jump random_bg
    if r == 25:
        if first_r25:
            show girl1 sad at right
            e "Captain, have you heard of black holes?"
            captain "I've heard of them, but I don't know much about them..."
            show girl4 normal at left
            j "Beyond a black hole's event horizon, even light cannot escape. Far enough away, though, stable orbits are possible."
            j "We must keep a safe distance. Don't mistake the glowing accretion disk for the black hole itself."
            hide girl1 sad
            hide girl4 normal
            $ first_r25 = False
            jump random_bg
        else:
            scene bg blackh
            play sound "audio/alert.wav"
            with (sector_dissolve if reduced_fx else alert_flash)
            show girl1 sad at right
            e "Emergency! The [shipname] is drifting toward the black hole! We're still outside the event horizon. Fire the escape thrusters!"
            s "Escape course locked! This will take a lot of power. Everyone, strap in!"
            hide girl1 sad
            $ i = renpy.random.choice([1,2])
            if i == 1:
                $ power -= 4000
                " POWER = [power] (-4000)"
                if power < 0:
                    jump end
            else:
                $ power -= 7500
                " POWER = [power] (-7500)"
                if power < 0:
                    jump end
            jump random_bg
    if r == 26:
        scene bg ap1
        with sector_dissolve
    if r == 27:
        scene bg ap2
        with sector_dissolve
    if r == 28:
        scene bg ap3
        with sector_dissolve
    if r == 29:
        scene bg ap4
        with sector_dissolve
    if r == 30:
        scene bg ap5
        with sector_dissolve
    if r == 31:
        scene bg ap6
        with sector_dissolve
    if r == 32:
        scene bg ap7
        with sector_dissolve
    if r == 33:
        scene bg ap8
        with sector_dissolve
    if r == 34:
        scene bg ap9
        with sector_dissolve
    if r == 35:
        scene bg ap10
        with sector_dissolve
    if r == 36:
        scene bg ap11
        with sector_dissolve
    if r == 37:
        scene bg ap12
        with sector_dissolve
    if r == 38:
        scene bg ap13
        with sector_dissolve
    if r == 39:
        scene bg ap14
        with sector_dissolve
    if r == 40:
        scene bg ap15
        with sector_dissolve
    if r == 41:
        scene bg ap16
        with sector_dissolve
    if r == 42:
        scene bg ap17
        with sector_dissolve
    jump find_star
    
label kitchen:
    m "Your suit's drinking port is sanitized. Wait for cabin pressure to stabilize before opening your visor to eat. Let's get home safely."
    show girl2 normal at right
    # if money less than 200 go out
    if money < 200:
        m 'We can\'t afford a meal today.'
        hide girl2 normal
        jump onp
    python:
        eat_time = renpy.random.choice(['breakfast', 'lunch', 'dinner'])
        food = Random_Food()
        m1 = 'For %s today, I made %s. Do you like it, Captain?'  % (eat_time, food)
        m2 = 'Captain, how was %s? Did you enjoy the %s?' % (eat_time, food)
        msay = renpy.random.choice([m1,m2])
    m '[msay]'
    menu:
        "Delicious! A real treat.":
            python:
                money -= 200
                if hp < 100:
                    add_hp = True
                    hp += 20
                else:
                    add_hp = False
            m "Thank you!"
            if add_hp:
                " HP = [hp] (+20), MONEY = [money] (-200)"
            else:
                " HP = [hp] (+0), MONEY = [money] (-200)"
        "Is this one of the ten worst dishes in the universe?":
            python:
                money -= 200
                i = renpy.random.choice([1,2])       
            if i == 1:
                python:
                    if hp < 100:
                        hp += 60
                        add_hp = True
                    else:
                        add_hp = False
                m "I'll do better next time, Captain."
                if add_hp:
                    " HP = [hp] (+60), MONEY = [money] (-200)"
                else:
                     " HP = [hp] (+0), MONEY = [money] (-200)"
            elif i == 2:
                $ hp -= 60
                m "Captain, what on earth are you talking about?!"
                " HP = [hp] (-60), MONEY = [money] (-200)"
    hide girl2 normal
    jump onp
    
label special:
    jump send_detective

label send_detective:
    "Drag a crewmate to Earth on the right to put her aboard the escape pod. Your choice will be the final entry in the ship's log."
    call screen send_detective_screen
    captain "I've decided to send [detective] back to [earth]."
    jump end
