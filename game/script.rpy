# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.
init python:
    import math

    class Shaker(object):
        anchors = {
            'top': 0.0,
            'center': 0.5,
            'bottom': 1.0,
            'left': 0.0,
            'right': 1.0,
        }

        def __init__(self, start, child, dist):
            if start is None:
                start = child.get_placement()
            self.start = [self.anchors.get(i, i) for i in start]
            self.dist = dist
            self.child = child

        def __call__(self, t, sizes):
            def fti(x, r):
                if x is None:
                    x = 0
                if isinstance(x, float):
                    return int(x * r)
                else:
                    return x

            xpos, ypos, xanchor, yanchor = [fti(a, b) for a, b in zip(self.start, sizes)]
            xpos = xpos - xanchor
            ypos = ypos - yanchor

            nx = xpos + (1.0 - t) * self.dist * (renpy.random.random() * 2 - 1)
            ny = ypos + (1.0 - t) * self.dist * (renpy.random.random() * 2 - 1)

            return (int(nx), int(ny), 0, 0)

    def _Shake(start, time, child=None, dist=100.0, **properties):
        move = Shaker(start, child, dist=dist)
        return renpy.display.layout.Motion(move, time, child, add_sizes=True, **properties)

    Shake = renpy.curry(_Shake)
init:
    $ sshake = Shake((0, 0, 0, 0), 1.0, dist=15)

init python:
    # Fungsi untuk memutar suara ketikan untuk setiap karakter
    def typing_sound(event, **kwargs):
        if event == "show":
            renpy.music.play("text.wav", channel="sound")  # Hapus loop=True
            renpy.audio.music.set_volume(5.0, channel="sound")
        elif event == "slow_done" or event == "end":
            renpy.music.stop(channel="sound")


#define e = Character("Eileen")
define p = Character("Pesan Moral",color="#000000",callback=typing_sound)
define Nanda = Character("Nanda",color="#009900", who_xpos = 1000, who_ypos = 40,callback=typing_sound)
define n = Character("...",color="#009900", who_xpos = 1000, who_ypos = 40,callback=typing_sound)
define e = Character("elu",callback=typing_sound,color="#333A73")
define t = Character("pak Tatang",callback=typing_sound,color="#A66E38")
define npc = Character("...",callback=typing_sound)
image bg_kamar = "/images/bg/kamarSIANG.png" 
image elu = "/images/mc/nguap.png"
image elu_normal = "/images/mc/normal.png"
image elu_kaget = "/images/mc/kaget2.png"
image elu_gelisah = "/images/mc/gelisah.png"
image bg_gerbang = "/images/bg/gerbang.png"
image elu_senyum = "/images/mc/senyum.png"
image elu_bicara = "/images/mc/bicara.png"
image elu_sinis = "/images/mc/sinis.png"
image nanda_gelisah2 = "/images/nanda/gelisah2.png"
image elu_marah = "/images/mc/marah.png"
image elu_gelisah2 = "/images/mc/gelisah2.png"
image nanda_gelisah = "/images/nanda/gelisah.png"
image nanda_marah = "images/nanda/marah.png"
image nanda_marah2 = "/images/nanda/marah2.png"
image nanda_senyum = "/images/nanda/senyum.png"
image bg_kelas = "/images/bg/kelas.png"
image splashs = "/images/splash.png"
image bg_lorong = "/images/bg/lorong1.png"
image elu_gelisah3 = "/images/mc/gelisah3.png"
image pak_tatang = "/images/dosen/tatang/normal.png"
image tatang_bicara = "/images/dosen/tatang/bicara.png"
image tatang_heran = "/images/dosen/tatang/heran.png"
image tatang_marah = "/images/dosen/tatang/marah1.png"
image tatang_marah2 = "/images/dosen/tatang/marah2.png"
image elu_gelisah4 = "/images/mc/gelisah4.png"
image elu_kaget3 = "/images/mc/kaget3.png"
image nanda_kaget = "/images/nanda/kaget.png"
image nanda_bicara = "/images/nanda/bicara.png"
image bg_lorongSore = "/images/bg/lorong_sore.png"
image npc = "/images/mc/temen.png"
image lapangan = "images/bg/basket.png"
image parkiran = "/images/bg/parkiran.png"
image jalan = "/images/bg/jalan.png"
image kamarSORE = "/images/bg/kamarMLM.png"
label splashscreen:
    scene black
    with Pause(1)
    play sound "splash.wav"
    show text "Developed By~" with dissolve
    with Pause(1)
    
    hide text
    
    show splashs with dissolve
    with Pause(3)

    scene black with dissolve
    with Pause(1)

    return


# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.
    "di cerita ini lu adalah maba yang baru masuk kampus"
    "seiring berjalannya perkuliahan lu akan mendapatkan pengalaman yang menyenangkan dan juga sebaliknya"
    "lu harus mendapatkan pujaan hati di kampus dan mempertahankan hubungan lu dari rintangan masalah"
    "selamat bermain para jones"
    "good luck...."
    scene bg_kamar 
    with dissolve
    play music "lagu2.mp3"

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    "*suara alarm*  kring~ kring~ kring"
    show elu at Position(yalign=0.47) with dissolve

    # These display lines of dialogue.
    e "WHOAAAAAAHHHH~"
    hide elu
    show elu_normal at Position(yalign=0.47)
    e "hmmmm"
    e "EH! jam berapa ini?"
    hide elu_normal
    show elu_kaget at Position(yalign=0.47)
    e "anjir udh jam segini?"
    e "kesiangan gue cok!"
    e "sempet gk ya gua masuk kelas?"
    hide elu_kaget
    show elu_gelisah at Position(yalign=0.47)
    e "pasti kena marah Dosen lagi ini mah"
    hide elu_gelisah with moveoutright
    pause(5.0)
    
    "*lu pun buru-buru mandi dan ganti baju dan berangkat ke kampus tercinta*"
    stop music
    scene bg_gerbang
    play music "lagu1.mp3"
    with dissolve
    show elu_senyum at Position(yalign=0.47) with dissolve
    e "akhirnya sampai juga"
    hide elu_senyum
    show elu_bicara at Position(yalign=0.47)
    e "moga aja masih sempet"
 
    #show nanda_gelisah2 at Position(yalign=0.47) with moveinright
    #pause(0.0)
    hide nanda_gelisah2
    hide elu_bicara
    play sound "punch.mp3"
    scene bg_gerbang at Shake((0.5, 1.0, 0.5, 1.0), 1.0, dist=5)
    "*DUAGHH*"
    stop music
    
    "tiba-tiba ada yang menabrak lu dari belakang"
    show nanda_gelisah2 at Position(yalign=0.47)
    n "Aduh~"
    n "maaf banget kak saya gak liat,lagi buru-buru"
    hide nanda_gelisah2
    
    menu:
        "Bentak":
            play music "serius.mp3"
            show elu_marah at Position(xalign=0.1, yalign=0.47)
            e "apaan nih? kalo jalan tuh liat-liat napa!"
            hide elu_marah
            show nanda_marah at Position(xalign=0.9, yalign=0.47)
            n "ya maafin napa, gw lagi buru-buru"
            n "jadi cowok tu jangan kasar ke cewek!"
            hide nanda_marah
            jump game_over1

        "Maafin":
            play music "lagu1.mp3"
            show elu_gelisah2 at Position(xalign=0.1, yalign=0.47)
            e "eh-"
            hide elu_gelisah2
            show elu_bicara at Position(xalign=0.1, yalign=0.47)
            e "iya.. iya mbak silahkan di lanjut"
            hide elu_bicara
            show elu_senyum at Position(xalign=0.1, yalign=0.47)
            e "maaf juga ngehalangin jalan mbak"
            hide elu_senyum
            show nanda_gelisah at Position(xalign=0.9, yalign=0.47)
            n "sekali lagi maaf banget kak"
            hide nanda_gelisah
            show nanda_senyum at Position(xalign=0.9, yalign=0.47)
            n "kalo begitu saya duluan ya"
            n "dah~"
            hide nanda_senyum with dissolve
            show elu_sinis at Position(xalign=0.1, yalign=0.47)
            e "apa sih tu cewek? gak jelas banget"
            hide elu_sinis
            show elu_senyum at Position(xalign=0.1, yalign=0.47)
            e "tapi cantik juga sih"
            hide elu_senyum
            show elu_bicara at Position(xalign=0.1, yalign=0.47)
            e "mending gua buru-buru masuk kelas aja"
            stop music
            jump kelas

        "Tampar":
            play sound "slap.mp3"
            "*PLAK*"
            stop music
            "...."
            play music "serius.mp3"
            show nanda_marah at Position(xalign=0.9, yalign=0.47)
            n "DASAR COWOK KASAR!"
            hide nanda_marah
            show nanda_marah2 at Position(xalign=0.9, yalign=0.47)
            n "BERANINYA MAIN TANGAN KE CEWEK!"
            hide nanda_marah2
            jump game_over2

    # This ends the game.

    return

label kelas:
    stop music
    play music "kelas.mp3"
    scene bg_lorong with dissolve
    
    show elu_gelisah3 at truecenter
    e "kira-kira bakalan dimarahin dosen gk ya?"
    show elu_gelisah2 at truecenter
    e "ah bodo lah masuk aja"
    show elu_senyum at truecenter
    e "bismillah~"
    scene bg_kelas
    with dissolve
    "krieet~"
    show elu_bicara at truecenter
    with dissolve
    e "assallam-" 
    hide elu_bicara
    show pak_tatang at truecenter
    t "....?"
    hide pak_tatang
    show tatang_bicara at truecenter
    t "siapa itu yang baru masuk?"
    hide tatang_bicara
    show elu_senyum at Position(yalign=0.47)
    e "saya pak hehe"
    hide elu_senyum
    show tatang_heran at truecenter
    t "oh {b}Rendra{/b} toh"
    hide tatang_heran
    show tatang_bicara at truecenter
    t "Rendra kenapa kamu terlambat?"
    hide tatang_bicara
    show elu_gelisah2 at truecenter
    e "ehh?"
    hide elu_gelisah2
    
    menu:
        "push rank Valo pak hehe~":
            show elu_gelisah4 at truecenter
            e "semalem saya push rank valorant pak sampe pagi hehe"
            hide elu_gelisah4
            show tatang_marah at truecenter
            t "baguuss kamu ya"
            t "nge game terus, jago enggak bego iya"
            hide tatang_marah
            show tatang_marah2 at truecenter
            t "keluar kamu dari kelas saya!"
            hide tatang_marah2
            jump game_over3
        "kejebak macet pabrik":
            show elu_gelisah4 at truecenter
            e "emmm-"
            hide elu_gelisah4
            show elu_gelisah2 at truecenter
            e "tadi saya kejebak macet pabrik di jalan pak"
            hide elu_gelisah2
            show tatang_marah at truecenter
            t "hadeeeh"
            t "makanya biasakan bangun pagi biar gak kejebak macet di jalan"
            hide tatang_marah
            show tatang_bicara at truecenter
            t "yasudah sini masuk"
            t "pintu nya di tutup juga"
            hide tatang_bicara
            show tatang_heran at truecenter
            t "karna terlambat saya kasih minus nilai kamu"
            hide tatang_heran
            show elu_bicara at truecenter
            e "baik pak saya catat"
            hide elu_bicara
            show tatang_bicara at truecenter
            t "karna kamu terlambat saya minta untuk ketua kelas mencatat nya"
            t "mana nih ketua kelas nya?"
            hide tatang_bicara
            show tatang_heran at truecenter
            t "{b}nanda{/b} sini kamu, kamu ketua kelasnya kan? tolong cata Rendra yang telat"
            hide tatang_heran
            show nanda_senyum at truecenter
            with dissolve
            n "baik pak akan saya catat"
            hide nanda_senyum
            show elu_kaget3 at Position(xalign=0.1, yalign=0.47)
            show nanda_kaget at Position(xalign=0.9, yalign=0.47)
            "LAH KOK!"
            hide nanda_kaget
            hide elu_kaget3
            show tatang_bicara at truecenter
            t "kenapa?"
            t "kalian udah kenal?"
            hide tatang_bicara
            show elu_bicara at Position(xalign=0.1, yalign=0.47)
            e "iya pak sebelumnya kita ketemu di gerbang tadi"
            hide elu_bicara
            show nanda_gelisah at Position(xalign=0.9, yalign=0.47)
            n "iya betul pak"
            hide nanda_gelisah
            show tatang_bicara at truecenter
            t "yasudah kalau begitu kembali ke kursi kalian"
            hide tatang_bicara
            "BAIK PAK!"
            show nanda_bicara at Position(xalign=0.9, yalign=0.47)
            n "eh tadi maafin gw ya"
            n "oh ya kenali gw {b}nanda Purti Aulia{/b} panggil aja nanda ya"
            show elu_bicara at Position(xalign=0.1, yalign=0.47)
            e "iya gakpapa santai aja"
            e "kenalin juga gw {b}Bagus Rendra subagja{/b} panggil aja rendra"
            show nanda_senyum at Position(xalign=0.9, yalign=0.47)
            Nanda "okeh siap~"
            hide nanda_senyum
            hide nanda_bicara
            hide elu_bicara
            "*setelah matakuliah selesai, kelas pun berakhir*"
            jump pulang
        "begadang ngerjain tugas":
            show elu_gelisah4 at truecenter
            e "e...."
            e "semalam saya ngerjain tugas dari bapak sampai pagi pak hehe"
            hide elu_gelisah4
            show pak_tatang at truecenter
            t "hmm...?"
            hide pak_tatang
            show tatang_bicara at truecenter
            t "tugas?"
            t "sejak kapan saya kasih tugas? ini kan hari pertama kalian masuk"
            hide tatang_bicara
            show tatang_marah2 at truecenter
            t "ok Rendra Sekarang Kamu KELUAR Dari kelas saya"
            jump game_over4
        "ban motor pecah":  
            show elu_gelisah2 at truecenter
            e "anu pak"
            e "ban motor saya pecah di jal-"
            hide elu_gelisah2
            show tatang_marah2 at truecenter
            t "sudah cukup!"
            t "tutup pintunya dari luar!"
            jump game_over5
        

return

label pulang:
    stop music
    scene bg_lorongSore
    with dissolve
    play music "lagu4.mp3"
    menu:
        "langsung ciao pulang":
            p "yah elah tong nongkrong dulu apa bareng temen"
            p "inget networking itu penting dalam dunia kampus, jangan jadi kupu-kupu(kuliah pulang-kuliah pulang)kayak author NOLEP :)"
        "nongkrong bareng temen":
            scene black with dissolve
            "*setelah berbincang dan dan ngobrol-ngobrol santai akhirnya lu memutuskan untuk pulang*"
            scene lapangan with dissolve
            show elu_bicara at truecenter
            with dissolve
            e "eh gw duluan ya, udah mau magrib soalnya"
            hide elu_bicara
            show npc at truecenter
            with dissolve
            npc "iya hati-hati di jalan ya"
            hide npc
            "*lu pun beranjak dari tongkrongan dan mengambil motor di parkiran*"
            scene parkiran with dissolve
            show elu_bicara at truecenter
            with dissolve
            e "ok gas pulang"
            e "bismillah~"
            scene jalan with dissolve
            hide elu_bicara
            show elu_senyum at truecenter
            with dissolve
            e "...?"
            hide elu_senyum
            show elu_bicara at truecenter
            e "siapa tu magrib-magrib gini masih di luar?"
            hide elu_bicara
            "*lu pun mendekat untuk memastikan siapa dia*"
            show elu_bicara at truecenter
            e "loh..?"
            e "nanda?"
            hide elu_bicara
            show nanda_bicara at Position(xalign=0.9, yalign=0.47)
            with dissolve
            n "loh"
            n "ren? belom pulang?"
            
            show elu_bicara at Position(xalign=0.1, yalign=0.47)
            e "ini gua mau pulang"
            e "lu ngapain magrib masih kelayapan nan?"
            show nanda_bicara at Position(xalign=0.9, yalign=0.47)
            Nanda "gua abis ikut kegiatan ORMAWA jadi pulang magrib"
            hide nanda_bicara
            show nanda_gelisah at Position(xalign=0.9, yalign=0.47)
            Nanda "ini lagi nunggu angkutan umum tapi gk ada yang lewat"
            hide nanda_bicara
            hide nanda_gelisah
            hide elu_bicara
            menu:
                "anterin nanda pulang":
                    show elu_bicara at Position(xalign=0.1, yalign=0.47)
                    e "ayo sini naik"
                    show nanda_bicara at Position(xalign=0.9, yalign=0.47)
                    Nanda "eh..?"
                    Nanda "apaan nih ren?"
                    show elu_bicara at Position(xalign=0.1, yalign=0.47)
                    e "udah sini naik jangan ngeyel"
                    show nanda_gelisah at Position(xalign=0.9, yalign=0.47)
                    Nanda "eh gk usah ren, gua disini aja nunggu angkot"
                    show elu_senyum at Position(xalign=0.1, yalign=0.47)
                    e "ini udah magrib lho, mau lu di gondol kalong wewe?"
                    show nanda_gelisah at Position(xalign=0.9, yalign=0.47)
                    Nanda "emmmm"
                    show nanda_gelisah at Position(xalign=0.9, yalign=0.47)
                    Nanda "yaudah deh gw ikut ya"
                    show elu_gelisah2 at Position(xalign=0.1, yalign=0.47)
                    e "btw ntar minta no wa ya, soalnya gw blom masuk grup kelas"
                    show nanda_senyum at Position(xalign=0.9, yalign=0.47)
                    Nanda "oke siap~"
                    hide elu_bicara
                    hide elu_senyum
                    hide nanda_bicara
                    hide nanda_gelisah
                    hide elu_gelisah2
                    hide nanda_senyum
                    scene black with dissolve
                    "*akhirnya lu pun nganterin doi pulang kerumahnya*"
                    stop music
                    scene kamarSORE with dissolve
                    show elu_bicara at truecenter
                    e "ahhh akhirnya pulang"
                    hide elu_bicara
                    show elu_sinis at truecenter
                    e "capet banget hari ini njir, mana tugas kampus susah semua lagi"
                    hide elu_sinis
                    show elu_senyum at truecenter
                    e "mending gw langsung turu aja"
                    e "bodo amat gk perlu mandi, mandi hanyalah mitos"
                    jump ending_chapter1
                "bodo amat mending pulang":
                    "GAME OVER"
                    p "woi titid! kalo ada orang kesusahan tu di bantu napa"
                    p "apalagi ini cewek magrib-magrib masih di luar, tega lu?"

return
label ending_chapter1:
    scene kamarSORE with dissolve
    play music "win.mp3"
    "SELAMAT KAMU MENYELASAIKAN CHAPTER PERTAMA!"
    stop music
    p "ciee cieee abis nganterin doi pulang nich"
    p "udah gitu dapet nomornya lagi, hoki bet lu su, pertahankan hubungan mu dengan doi"
    p "jangan kayak author, jomblo terus :("
    return

label game_over1:
    "GAME_0VER!"
    p "makanya kalo jadi cowok tu jangan main asal marah aja, sabar boy.. semua bisa di selesaikan dengan kepala dingin"
    return  # Mengakhiri permainan atau kembali ke menu utama

label game_over2:
    "GAME_OVER!"
    p "jadi cowok tuh ngotak dikit njing, jangan maen asal pukul"
    return  # Mengakhiri permainan atau kembali ke menu utama

label game_over3:
    scene black
    "GAME OVER!"
    p "mampus kena semprot dosen, makanya pola tidur tu di jaga, pake alesan push rank segala, mending lu buang tu device kentang awowkwowk"
    return

label game_over4:
    scene black
    "GAME OVER!"
    p "bohong aja gak becus apalagi dapetin dia =_="
    return

label game_over5:
    scene black
    p "jiaakkh pake alesan ban bocor segala udah tau alesan klasik masih di pake"
    "tutup pintu dari luar(di suruh keluar kelas dan jangan masuk) adalah kata-kata horror dari entitas pengajar di perguruan tinggi"

