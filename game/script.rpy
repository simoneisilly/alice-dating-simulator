#character initializations
define a = Character("licey")
define s = Character("seemone")
define m = Character("maheeva")
define z = Character("zheewee")

define nw = Character("nightwing")

#image scaling
image alice autistic:
    "images/alice/alice_autistic.png"
    zoom 0.5
image alice awkward:
    "images/alice/alice_awkward.png"
    zoom 0.5
image alice bwahh:
    "images/alice/alice_bwahh.png"
    zoom 0.5
image alice cry:
    "images/alice/alice_cry.png"
    zoom 0.5
image alice cutie:
    "images/alice/alice_cutie.png"
    zoom 0.5
image alice disapointed:
    "images/alice/alice_disapointed.png"
    zoom 0.5
image alice disgust:
    "images/alice/alice_disgust.png"
    zoom 0.5
image alice eyeroll:
    "images/alice/alice_eyeroll.png"
    zoom 0.5
image alice guh:
    "images/alice/alice_guh.png"
    zoom 0.5
image alice hungry:
    "images/alice/alice_hungry.png"
    zoom 0.5
image alice intruiged:
    "images/alice/alice_intruiged.png"
    zoom 0.5
image alice joyful:
    "images/alice/alice_joyful.png"
    zoom 0.5
image alice jumpscare:
    "images/alice/alice_jumpscare.png"
    zoom 0.5
image alice listen:
    "images/alice/alice_listen.png"
    zoom 0.5
image alice lounge:
    "images/alice/alice_lounge.png"
    zoom 0.5
image alice lunge:
    "images/alice/alice_lunge.png"
    zoom 0.5
image alice noway:
    "images/alice/alice_noway.png"
    zoom 0.5
image alice pog:
    "images/alice/alice_pog.png"
    zoom 0.5
image alice ponder:
    "images/alice/alice_ponder.png"
    zoom 0.5
image alice stern:
    "images/alice/alice_stern.png"
    zoom 0.5
image alice straightteeth:
    "images/alice/alice_straightteeth.png"
    zoom 0.5
image alice upset:
    "images/alice/alice_upset.png"
    zoom 0.5
image alice malfoy:
    "images/alice/alice_malfoy.png"
    zoom 0.5

image simone seacreature:
    "images/simone/simone_seacreature.png"
    zoom 0.5
image simone smile:
    "images/simone/simone_smile.png"
    zoom 0.5
image simone apauled:
    "images/simone/simone_apauled.png"
    zoom 0.5
image simone consider:
    "images/simone/simone_consider.png"
image simone shame:
    "images/simone/simone_shame.png"
    zoom 0.5
image simone decline:
    "images/simone/simone_decline.png"
    zoom 0.5
image simone ok:
    "images/simone/simone_ok.png"
    zoom 0.5
image simone scared:
    "images/simone/simone_scared.png"
    zoom 0.5



# endings
default persistent.ending_sleepy = False
default persistent.ending_lonely = False
default persistent.ending_love = False
default persistent.ending_triangle = False
default persistent.ending_square = False
default persistent.ending_pentagon = False
default persistent.ending_detention = False

#affection
default squid_points = 0
default meat_points = 0
default grime_points = 0
default drive_points = 0

#affection points are how much a bachelor likes you
#0 is neutral, >1 means they like you, <1 means they HAAATE you!!!!!!!!!

label start:
    scene black
    $ intro_card = VBox(
        Transform("images/simone/sim1.png", xalign=0.5, zoom=0.5, size=(400,400)),
        Text("a sim1 production", xalign=0.5, size=28, colour="#ffffff"),
        spacing=10
    )
    show expression intro_card at truecenter:
        alpha 0.0
        linear 1.0 alpha 1.0
        pause 2.0
        linear 1.0 alpha 0.0
    pause 5.0
    hide expression intro_card

    "alice is such a sugoi baka!! and is LOOKING FOR LOVE!!!!"
    "help her get through a typical day at shitstain highschool and maybe end the day with a hot boyfriend on your arm"

        
    scene houses1
    window hide
    play sound "audio/music/morningmood.mp3" noloop
    pause 5
    window show

    show alice jumpscare at center
    play sound "door.mp3" volume 2
    a "OH MY GOD"
    play sound "audio/alicenoises/ahhhh.mp3"
    a "IM GONNA BE LATE FOR SCHOOL!!!!!!!!"

    window hide
    play sound "stumble.mp3"
    queue sound "stumble.mp3"
    pause 0.2

    show alice jumpscare at center:
        linear 0.5 xalign 1.5
    pause 0.5

    scene houses2
    show alice jumpscare at center:
        xalign -0.5
        linear 1.0 xalign 1.5
    pause 1.0

    scene houses3
    show alice jumpscare at center:
        xalign -0.5
        linear 1.0 xalign 1.5
    pause 1.0

    hide alice
    window hide

    scene front
    show alice jumpscare at left with moveinleft
    pause 0.3
    show alice listen
    a "phew i made it"
    a "it sure wouldve been a cowabummer if i was late..."
    show alice cutie
    play sound "alicenoises/myeahyeah.mp3"
    a "KYAHH~!!!"
    show alice autistic at left
    play sound "brickslide.mp3"
    pause 0.1
    show simone seacreature at right with moveinright
    pause 0.3

    play sound "hipoopy.mp3"
    s "hi alice!!!!1"
    show alice autistic at left
    show simone smile at right
    s "its me,,, youre good friend simome oulete"
    show alice ponder at left
    show simone smile at right
    play sound "audio/alicenoises/hello.mp3"
    a "hello simtwo ovulate."
    show simone consider at right:
        xalign 0.999
    s "something is different about today"
    s "its almost like..."
    show simone seacreature at right
    play sound "audio/music/carelesswhisper.mp3"
    pause 2
    s "LOVE is in the air."
    show alice pog at left
    play sound "audio/alicenoises/meow1.mp3"
    a "oh gee wililkers... BAKA!"
    menu:
        a "..."

        "ask anyone likes me":
            a "you dont think..."
            show alice cutie
            play sound "alicenoises/myeaahh.mp3"
            a "anyone has a big crush on LITTLE OL ME do you??????"
            show alice stern
            s "hmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmmm"
            s "not that i know of lmao"
            s "but hey its a new day,, go out and meet some people maybe that'll change things"
            s "go make a good not first impression since weve met these people before"

        "act nonchalant and tuff":
            show alice malfoy
            a "heh,"
            show alice bwahh
            a "i DONT care"
            a "im too alpha to be tied down to some chump"
            show simone ok
            s "OKAYY"
            show simone smile
            s "playing hardball huh"
            s "i see i see..."
            s "well theres some single fellas and fellettes here at shitstain high,"
            s "just incase youre on the prowl"
            show alice listen

    # Both choices automatically merge right here!
    $ yawns = 0

    while yawns < 5:
        play sound "bigyawn.mp3"
        menu:
            s "yaaaaaaawn"

            "yawn back":
                a "yaaaawn"
                play sound "smallyawn.mp3"
                $ yawns += 1

            "get on with your school day":
                $ yawns = 99

#sleepy empath ending
    if yawns == 5:
        show alice hungry at left
        play sound "loudyawn.mp3"
        a "YAAAAAAWNNNNNNNNNNNN"
        scene black with fade
        "your eyelids are heavy af and slam shut"
        play sound "alice.mp3"
        s "yo YO ALICE ALICE"
        play sound "wham.mp3" volume 3
        "you conk the fuck out and collapse to the floor"
        play sound "sleep.mp3"
        pause 5
        scene frontnight with fade
        $ persistent.ending_sleepy = True
        show screen ending_popup("sleepy empath ending")
        play sound "achievement.mp3"
        show alice straightteeth at left
        a "oughhhh"
        a "my head..."
        a "where,,,am i..?what happened"
        show alice disgust at left
        play sound "audio/alicenoises/ahhhh.mp3"
        a "ITS NIGHT???"
        a "WHAT"

        show simone apauled at right with moveinright
        play sound "alice.mp3"
        s "ALICE!!!!!!!!!!!"
        s "youre awake!!!"
        show simone seacreature at right
        s "what happened why did you keep yawning at me"
        show alice malfoy at left
        play sound "alicenoises/hooohoooo.mp3"
        a "thats how you know im not a cycle path"
        a "im not a psychopath because i yawn at people"
        a "its true trust me im an empath"
        show alice disapointed at left
        stop sound
        show simone scared
        s "ok dork well you managed to sleep through the entire school day"
        show simone smile
        s "you missed out all the awesome hot sexy hunks you couldve been romancing"
        show alice cry
        a "FUCK"
        show alice disapointed
        a "cant i just talk to them tomorrow"
        s "nah today was your only chance"
        s "they all became transfer students and trasferred lol"
        s "nice one dingbat"
        show alice disgust
        a "FUCKKKKKKK!!!!!!!!!!!!!!!"

        scene black with fade
        play sound "audio/music/wahwaaahh.mp3"
        centered "{size=+20}you got the sleepy empath ending\nnice one idiot{/size}" with dissolve

        return

    else:
        play sound "schoolbell.mp3"
        pause 1
        show alice ponder at left
        a "guh! thats the warning bell!!!"
        a "we better get to class brudda"
        show simone ok at right
        s "you right"
        hide simone
        hide alice
        with moveouttop
        pause 0.5

    scene hallway1
    show alice ponder at center with moveinbottom
    pause 0.3
    show alice lunge
    a "where did sonome go???"
    show alice eyeroll
    a "ugh,, that baka..."
    a "i guess ill go in alone..!"
    show alice ponder
    a "theres still some time before class,"
    a "i think i will..."
    
#first encounter branch
    menu:
        "go to the library":
            a "heh, yeah! ill go to the library!!"
            a "you know what they say,"
            a "a book a day keeps the"
            a "..."
            a "bedbugs away"
            return

        "go to the theatrium":
            a "ill go to the theatrium!"
            a "ill practice my acting before class, heh.."
            a "ROMEO ROMEO"
            a "still got it"
            return

        "go to the fountain outside":
            a "i know i just got here"
            a "but mama NEEDS some fresh air ASAP!!!"
            show alice intruiged
            a "#breathedat"

            scene outsidefountain
            show alice cutie at left with moveinbottom
            pause 1.0
            "the water GURGLES and GALOSHES cutely"
            show alice joyful
            a "THIS WATER IS SO SUGOIIII!!!!!!!!!!"
            play sound "alicenoises/meow1.mp3"
            a "nya"
            pause 2.0
            show nightwing at right with moveinright
            "a man nonchalantly appears next to you"
            show alice awkward
            nw "who are you why are you making all that racket"
            #menu:
                #"AHHHH"




    return
