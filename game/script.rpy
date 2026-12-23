#character initializations
define a = Character("licey")
define s = Character("seemone")
define m = Character("maheeva")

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
image simone seacreature:
    "images/simone/simone_seacreature.png"
    zoom 0.5
image simone smile:
    "images/simone/simone_smile.png"
    zoom 0.5

# endings
default persistent.ending_sleepy = False
default persistent.ending_lonely = False
default persistent.ending_love = False
default persistent.ending_triangle = False
default persistent.ending_square = False
default persistent.ending_pentagon = False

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
    #play sound "stumble.mp3"
    #queue sound "stumble.mp3"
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
    s "something is different about today"
    s "its almost like..."
    pause 0.2
    show simone
    s "LOVE is in the air."
    play sound "audio/alicenoises/meow1.mp3"
    a "oh gee wililkers... BAKA!"



    return
