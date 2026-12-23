#character initializations

define a = Character("licey")
define s = Character("seemone")

#image scaling
image alice bwahh:
    "images/alice/alice_bwahh.png"
    zoom 0.5
image alice stern:
    "images/alice/alice_stern.png"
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
        pause 3.0
        linear 1.0 alpha 0.0
    pause 5.0
    hide expression intro_card

    "alice is such a sugoi baka!! and is LOOKING FOR LOVE!!!!"
    "help her get through a typical day at shitstain highschool and maybe end the day with a hot boyfriend on your arm"

    scene front

    show alice bwahh at left

    a "im alice"

    a "haha nana"

    show simone seacreature at right with moveinright
    show alice bwahh at left

    s "yo yo yo"

    show alice bwahh at left
    show simone smile at right

    s "alice you are sooooooo hot"

    show alice stern at left
    show simone smile at right

    a "you are sooooooo gay"
    a "and also a little bit sus"

    show alice stern at left
    show simone seacreature at right

    s "FUCK YOU"
    "the game ends kys"

    return
