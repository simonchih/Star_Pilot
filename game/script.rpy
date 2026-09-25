# You can place the script of your game in this file.

# Declare images below this line, using the image statement.
# eg. image eileen happy = "eileen_happy.png"

# Declare characters used by this game
default show_button_game_menu = False
default Display_Status = False
default iname = "賽門"
define captain = Character("iname", dynamic=True)

#define e = Character('Emma', color="#c8ffc8")
define e = Character('Emma', color="#c8ffc8",
    window_left_padding=200,show_side_image=Image("images/c1.png", xalign=0.0, yalign=1.0))
define e1 = Character('Emma', color="#c8ffc8",
    window_left_padding=260,show_side_image=Image("images/chara1BU0.png", xalign=0.0, yalign=1.0))
#define m = Character('Mary', color="f55645")
define m = Character('Mary', color="f55645",
    window_left_padding=200,show_side_image=Image("images/c2.png", xalign=0.02, yalign=1.0))
#define s  = Character('Selena', color = "8fc88f")
define s  = Character('Selena', color = "8fc88f",
     window_left_padding=200,show_side_image=Image("images/c3.png", xalign=0.0, yalign=1.0))
#define j = Character('Jamy', color = "1393ec")
define j = Character('Jamy', color = "1393ec",
    window_left_padding=200,show_side_image=Image("images/c4.png", xalign=0.02, yalign=1.0))

init:
    $ style.default.font = "wqy-zenhei.ttc"
    $ style.default.language = "eastasian"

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

            d = Transform("images/star.png", zoom=.02)
            for i in range(0, 50):
                self.add(d, 20)

            d = Transform("images/star.png", zoom=.025)
            for i in range(0, 25):
                self.add(d, 80)

            d = Transform("images/star.png", zoom=.05)
            for i in range(0, 25):
                self.add(d, 160)

            d = Transform("images/star.png", zoom=.075)
            for i in range(0, 25):
                self.add(d, 320)

            d = Transform("images/star.png", zoom=.1)
            for i in range(0, 25):
                self.add(d, 640)

            d = Transform("images/star.png", zoom=.125)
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
        f = ['蔥爆', '照燒', '番茄', '蝦仁', '紅燒', '什錦', '泰式', '日式', '韓式','酸辣','中華','蠔油', '咖哩', '麻油', '蔥蒜', '紅油', '台式', '滑蛋', '']
        m = ['牛肉', '牛腩', '牛雜', '牛排', '牛小排', '雞肉', '雞排','豬肉', '豬排','豬腳','羊肉','羊排', '煎魚','鮭魚','魚排','叉燒','鴨肉','鵝肉','蛇肉','蛙肉','排骨','鹿肉','鹿排','控肉']
        l = ['飯', '麵', '東粉', '麵線', '三明治', '河粉', '漢堡', '鍋']
        return renpy.random.choice(f)+renpy.random.choice(m)+renpy.random.choice(l)
        
image bg universe = "images/u1.jpg"
image bg p1 ="images/p1.jpg"
image bg p2 ="images/p2.jpg"
image bg p3 ="images/p3.jpg"
image bg p4 ="images/p4.jpg"
image bg p5 ="images/p5.jpg"
image bg p6 ="images/p6.jpeg"
image bg p7 ="images/p7.jpg"
image bg p8 ="images/p8.jpg"
image bg p9 ="images/p9.jpg"
image bg p10 ="images/p10.jpg"
image bg p11 ="images/p11.jpg"
image bg p12 ="images/p12.jpg"
image bg p13 ="images/p13.jpg"
image bg earth = "images/earth.jpg"
image bg zerg  = "images/zerg.jpg"
image bg zerg2 = "images/zerg2.png"
image bg blackh = "images/blackh.png"
image bg casino = "images/casino.png"
image bg ap1  = "images/ap1.png"
image bg ap2  = "images/ap2.png"
image bg ap3  = "images/ap3.png"
image bg ap4  = "images/ap4.png"
image bg ap5  = "images/ap5.png"
image bg ap6  = "images/ap6.png"
image bg ap7  = "images/ap7.png"
image bg ap8  = "images/ap8.png"
image bg ap9  = "images/ap9.png"
image bg ap10  = "images/ap10.png"
image bg ap11  = "images/ap11.png"
image bg ap12  = "images/ap12.png"
image bg ap13  = "images/ap13.png"
image bg ap14  = "images/ap14.png"
image bg ap15  = "images/ap15.png"
image bg ap16  = "images/ap16.png"
image bg ap17  = "images/ap17.png"
image bg ac1   = "images/ac1.png"
image bg ac2   = "images/ac2.png"
image bg ac3   = "images/ac3.png"
image girl1 all= Transform("images/chara1AL.png", zoom=0.65)
image girl1 normal="images/chara1BU0.png"
image girl1 angry="images/chara1BU1.png"
image girl1 sad="images/chara1BU2.png"
image girl1 happy="images/chara1BU3.png"
image girl2 normal ="images/chara2BU.png"
image girl2 all=  Transform("images/chara2AL.png", zoom=0.65)
image girl3 normal="images/chara3BU.png"
image girl3 all=  Transform("images/chara3AL.png", zoom=0.65)
image girl4 normal="images/chara4BU.png"
image girl4 all=  Transform("images/chara4AL.png", zoom=0.65)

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
        status = 'MONEY=%d, POWER=%d, SHIP=%d, HP=%d, 資產=%d' % (money, power, ship, hp, add_money)
    play music "hf07.mp3"
    scene bg universe
    $ show_button_game_menu = False #For debug only
label first_time:
    $ p = ""
    $ year = renpy.random.randint(10000, 90000)
    centered "西元 [year] 年，在浩瀚無際的宇宙中…"
    $ shipname = Random_Name(1, True)
    e1 "歡迎來到 [shipname] 號太空船！我是庶務長。艦長，您剛從冬眠系統中醒來，小心別著涼了哦。"
    e1 "請問艦長，您還記得自己的名字是？"
    $ iname = renpy.input("請輸入英文名字?") or "賽門"
    show girl1 happy at right
    captain "我當然記得我的名字叫 [iname]，謝謝。"
    hide girl1 happy
    e1 "再請問艦長，您知道現在是西元幾年麼？"
    $ iyear = renpy.input("請輸入西元年份?", allow="0123456789", length=5) or "2011"
    $ iyear = int(iyear)
    $ Display_Status = True
    if iyear == year:
        e1 "不管您怎麼知道的，艦長您記得不錯"
    else:
        show girl1 sad at right
        e "不對哦，現在是西元[year]年才對。"
        $ hp -= 20
        " HP = [hp] (-20)"
        hide girl1 sad
    e "艦長，還有問題的話，可以請問學務長哦"
    menu:
        "找學務長":
            show girl4 normal
            j "我是學務長，Jamy"
            j "首先我來說明一下，本艦[shipname]的目的是返回地球。"
            j "要返回地球需要找到回地球的蟲洞"
            j "不過找到回地球的天然蟲洞，機率比中樂透還低"
            j "所以需要收集POWER 60000來開啟蟲洞"
            j "另外艦上人員有Emma, Selena, Mary 和我Jamy"
            j "Selena是艦上的大副，Mary是主廚"
            j "艦長，您還有其它問題麼？"
            menu:
                "妳們為什麼這樣穿？":
                    j "艦上的人是西元2000的粉絲，所以這樣穿，算是復古裝囉~"
                "我要更改艦名":
                    $ shipname = renpy.input("請輸入英文名字?") or "企業號"
                    captain "艦名改成[shipname]"
                "沒問題了，謝謝":
                    pass
            hide girl4 normal
        "去艦長室":
            pass
label major:
    if power > 60000:
        show girl3 normal at right
        show girl1 happy at left
        s "是否要用能量開啟通往地球的蟲洞？"
        menu:
            "是":
                $ n = 'earth'
                play music "h55.mp3"
                jump find_star
            "否":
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
        e "航行了那麼久，終於發現可到地球的蟲洞！"      
label find_star:    
    if n == 'earth':
        scene bg earth 
        e "來到地球，我們的家了"
        show girl1 all at left
        e " [iname]艦長，恭喜您~"
        show girl2 all
        m "[iname]艦長，回去有機會一起用餐吧"
        show girl3 all at right
        s "[iname]艦長，這陣子您辛苦了"
        hide girl1 all
        show girl4 all at left
        j "[iname], I love you."
        scene black
        show expression (StarField().sm) as starfield   
        "*^*(^(&*&**^($~~~嗶嗶嗶~~~"
        s "艦長，發生緊急事件，必需使用僅能容納一人的救生船逃難"
        s "請問您要選誰逃離？"
        hide girl2 all
        hide girl3 all
        hide girl4 all
        menu:
            "自己":
                $ i = renpy.random.choice([0,1])
                if i == 0:
                    jump end
                else:
                    show girl1 angry
                    e "艦長，你說什麼!!#!@#$@^!"
                    "船上開始一團混亂，大家爭著上船，誰也不讓誰!!!"
                    $ ship = 0
                    "SHIP = [ship]"
                    jump end
            "捨身救人，選擇自己以外的人":
                jump special
    else:
        e "發現[n]星"
        #e "[p]" 
    menu:
        "準備登陸~":
            $ pmoney = renpy.random.choice([1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000])
            show girl3 normal at right
            s "準備登陸[n]星"
            hide girl3 normal
            jump onp
        "繼續在宇宙中航行":
            jump major
label end:
    "航行了[distance]光年…"
    if money <= 0:
        show girl1 angry at right
        e "艦長，我們窮到要賣[shipname]了"
        "GAME OVER"
    elif ship <= 0:
        show girl1 sad at right
        e "艦長，[shipname]已經不行了…"
        "GAME OVER"
    elif power <= 0:
        show girl1 angry at right
        e "艦長，都是您不注意能源的使用，現在我們只能困在宇宙中，哪兒也去不了"
        "GAME OVER"
    else:
        "製作者： FIC"
        "THE END"
    return

label onp:
         menu:
             "去廚房":
                 jump kitchen
             "探堪能源" if store_oil == True:
                 if hp < 20 or money < 2000:
                     e "無法執行"
                     " HP = [hp], MONEY = [money]. (HP<20 or MONEY<2000)"
                     jump onp
                 elif store_oil == False:
                     show girl1 sad
                     e "這個星球已經沒有能源了"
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
                         e "能源探堪完成，此星球已沒所需能源"
                         hide girl1 normal
                     else:
                         $ power += i
                         e "發現[i]能源"
                         " POWER = [power] (+[i]), MONEY = [money] (-2000), HP = [hp] (-20)"
                     jump onp
             "放假去" if money >= 1500:
                 if money < 1500:
                     show girl1 normal at right
                     e "沒錢放假遊玩囉"
                     hide girl1 normal
                 else:
                     python:
                         money -= 1500
                         hp = 100
                     " HP = [hp], MONEY = [money] (-1500)"
                 jump onp
             "購買經營權" if pbuy == False:
                 if money < pmoney:
                     show girl1 sad at right
                     e "沒錢買囉"
                     hide girl1 sad
                 elif pbuy:
                     pass #shouldn't execute
                 else:
                     python:
                         money -= pmoney
                         pmoney_t = pmoney // 20
                         add_money += pmoney_t                         
                         pbuy = True
                     " MONEY = [money] (-[pmoney]), 資產 = [add_money] (+[pmoney_t])"
                 jump onp
             "離開，航向宇宙" if power >= 500:
                 $ power -= 500
                 " POWER = [power] (-500)"
                 $ store_oil = True
                 $ pbuy = False
                 jump major
             "自爆" if power < 500:
                 $ ship = 0
                 " SHIP = [ship]"
                 jump end
    
label random_bg:
    $ distance += 1
    $ r = renpy.random.choice([1, 2,3, 4, 5, 6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42])
    $money += add_money
    
    hide girl1 norma
    hide girl1 angry
    hide girl1 sad
    hide girl1 happy
    hide girl2 normal
    hide girl3 normal
    hide girl4 normal
    
    " 資產收入，MONEY = [money] (+[add_money])"
    if r == 1:
        scene bg p1
    if r == 2:
        scene bg p2
    if r == 3:
        scene bg p3
        if first:
            captain "發現地球，我們終於可以回家了！"
            e "不是地球哦，這只是類地行星而以…"
            $ first = False
    if r == 4:
        scene bg p4
    if r == 5:
        scene bg p5
    if r == 6:
        scene bg p6
    if r == 7:
        scene bg p7
    if r == 8:
        scene bg p8
    if r == 9:
        scene bg p9
    if r == 10:
        scene bg p10
    if r == 11:
        scene bg p11
    if r == 12:
        scene bg p12
    if r == 13:
        scene bg p13
    if r == 14:
        scene bg casino
        show girl3 normal at right
        s "恭喜您獲得參加星際賭局的資格！"
        s "您將有機會贏得10000元，獲是輸掉10000元"
        s "艦長，請問您要參加麼？"
        hide girl3 normal
        menu:
            "當然要參加":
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
            "算了，下次吧":
                jump random_bg
    if r == 15:
        scene bg zerg
        show girl1 sad at right
        e "大批異形來襲！"
        hide girl1 sad
        $ i = renpy.random.choice([1,2])
        if i == 1:
            $ ship -= 10
            " SHIP = [ship] (-50)"
            if ship <= 0:
                jump end
            else:
                jump random_bg
        else :
            show girl1 happy at right
            e "太好了，報告艦長，一切平安無事"
            hide girl1 happy
            jump random_bg
    if r == 16:
        show girl1 normal at right
        e "最近物價上漲，開支大增了"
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
        e "有神祕人物，匯錢過來哦"
        hide girl1 happy
        $ i = renpy.random.choice([2000,1500,1000,500])
        $ money += i
        $ mmoney = " MONEY = %d (+%d)" % (money, i)
        "[mmoney]"
        jump random_bg
    if r == 18:
        show girl1 sad
        e "糟糕，能源槽遭撞擊破裂…"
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
        show girl1 happy
        e "收集到殘存在宇宙中的能源"
        hide girl1 happy
        $  i = renpy.random.choice([1000, 750, 500, 250])
        $ power += i
        $ mpower = " POWER = %d (+%d)" % (power, i)
        "[mpower]"
        jump random_bg
    if r == 20:
        scene bg ac3
        show girl3 normal at right
        s "行經小行星帶"
        hide girl3 normal
        python:
            i = renpy.random.choice([0, -5, -10, -15])
            ship += i
            mship = " SHIP = %d (%d)" % (ship, i)
        if i == 0:
            show girl3 normal
            e "一切平安，艦長"
            hide girl3 normal
        else:
            "[mship]"
            if ship <= 0:
                jump end
        jump random_bg
    if r == 21:
        scene bg ac2
        if money < 5000 :
            $ ship += 5
            e "發現廢棄的機具可供使用"
            " SHIP = [ship] (+5)"
        else :
            e "現在有人在販賣太空艦体，請問要購買麼？ ( SHIP + 50, MONEY - 5000)"
            menu:
                "購買":
                    python:
                        money -= 5000
                        ship += 50
                    " SHIP = [ship] (+50), MONEY = [money] (-5000)"
                "不買":
                    pass
        jump random_bg
    if r == 22:
        if money < 30000 and first_r24 == False:
            show girl1 happy
            e "協助捕捉宇宙金融Hacker，獲得大筆獎金"
            hide girl1 happy
            $ money += 20000
            " MONEY = [money] (+20000)"
        elif money < 30000:
            show girl1 happy at right
            e "稅務局退稅回來"
            hide girl1 happy
            $ money += 2000
            " MONEY = [money] (+2000)"
        else:
            show girl3 normal at right
            s "艦長您要花30000元加強[shipname]麼？這將使得[shipname]煥然一新哦。"
            menu:
                "是":
                    python:
                        ship += 150
                        money -= 30000
                    " MONEY = [money] (-30000), SHIP = [ship] (+150) "
                "否":
                    pass
        jump random_bg
    if r == 23:
        if first_r23:
            show girl1 sad at right
            e "真擔心有一天異形蟲王會找上來…"
            captain "異形蟲王…那是啥？"
            show girl4 normal at left
            j "異形蟲王是異形中的王，能毀滅宇宙中的任何東西。"
            hide girl1 sad
            hide girl4 normal
            $ first_r23 = False
            jump random_bg 
        else:
            scene bg zerg2
            show girl1 sad at right
            e "異形蟲王來襲！"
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
            e "萬一哪天遭到宇宙金融Hacker入侵，那就慘了…"
            captain "啥是宇宙金融Hacker呢？聽起來很厲害…"
            show girl4 normal at right
            j "宇宙金融Hacker是專門破解金融密碼的人，被入侵的人，會被盜走一大筆錢和留下一堆帳要繳。"
            hide girl1 sad
            hide girl4 normal
            $ first_r24 = False
            jump random_bg
        else:
            show girl1 sad
            e "不好了，我們遭到宇宙金融Hacker入侵"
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
            e "艦長，您知不知道，宇宙間存在著黑洞?"
            captain "有聽說，不過不是很了…"
            show girl4 normal at left
            j "黑洞可以將任何東西都吸入，甚至是光也逃不了"
            hide girl1 sad
            hide girl4 normal
            $ first_r25 = False
            jump random_bg
        else:
            scene bg blackh
            show girl1 sad at right
            e "緊急事件！ [shipname]遭到黑洞吸入，需要大批能源才能脫離…"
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
    if r == 27:
        scene bg ap2
    if r == 28:
        scene bg ap3
    if r == 29:
        scene bg ap4
    if r == 30:
        scene bg ap5
    if r == 31:
        scene bg ap6
    if r == 32:
        scene bg ap7
    if r == 33:
        scene bg ap8
    if r == 34:
        scene bg ap9
    if r == 35:
        scene bg ap10
    if r == 36:
        scene bg ap11
    if r == 37:
        scene bg ap12
    if r == 38:
        scene bg ap13
    if r == 39:
        scene bg ap14
    if r == 40:
        scene bg ap15
    if r == 41:
        scene bg ap16
    if r == 42:
        scene bg ap17
    
    jump find_star
    
label kitchen:
    show girl2 normal at right
    # if money less than 200 go out
    if money < 200:
        m '今天沒錢開動哦'
        hide girl2 normal
        jump onp
    python:
        eat_time = renpy.random.choice(['早上', '中午', '晚上'])
        food = Random_Food()
        m1 = '今天%s做的%s，艦長您喜歡吃麼？'  % (eat_time, food)  
        m2 = '艦長您好，還滿意今天%s做的%s麼？' % (eat_time, food)
        msay = renpy.random.choice([m1,m2])
    m '[msay]'
    menu:
        "做的好吃，真是難得的美味":
            python:
                money -= 200
                if hp < 100:
                    add_hp = True
                    hp += 20
                else:
                    add_hp = False
            m "謝謝"
            if add_hp:
                " HP = [hp] (+20), MONEY = [money] (-200)"
            else:
                " HP = [hp] (+0), MONEY = [money] (-200)"
        "這是傳說中的宇宙十大垃圾食物麼？":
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
                m "我會改進的，艦長"
                if add_hp:
                    " HP = [hp] (+60), MONEY = [money] (-200)"
                else:
                     " HP = [hp] (+0), MONEY = [money] (-200)"
            elif i == 2:
                $ hp -= 60
                m "艦長，您在瞎說什麼？？？"
                " HP = [hp] (-60), MONEY = [money] (-200)"
    hide girl2 normal
    jump onp
    
label special:
    screen send_detective_screen():

    # A drag group ensures that the detectives and the cities.
        draggroup:

        # Our detectives.
                drag:
                    drag_name "Emma"
                    child  Transform("images/chara1AL.png", zoom=0.2)
                    droppable False
                    dragged detective_dragged
                    xpos 100 ypos 100
                drag:
                    drag_name "Mary"
                    child Transform("images/chara2AL.png", zoom=0.2)
                    droppable False
                    dragged detective_dragged
                    xpos 200 ypos 100
                drag:
                    drag_name "Selena"
                    child Transform("images/chara3AL.png", zoom=0.2)
                    droppable False
                    dragged detective_dragged
                    xpos 100 ypos 300
                drag:
                    drag_name "Jamy"
                    child Transform("images/chara4AL.png", zoom=0.2)
                    droppable False
                    dragged detective_dragged
                    xpos 200 ypos 300

        # The cities they can go to.
                drag:
                    drag_name "Earth"
                    child  Transform("images/earth.jpg", zoom=0.2)
                    draggable False
                    xpos 450 ypos 140

label send_detective:
    "請問您要送誰回地球？"
    call screen send_detective_screen
    captain "決定送[detective]回[earth]"
    jump end
