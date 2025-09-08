import numpy as np

from PIL import Image, ImageFont,ImageDraw
import arabic_reshaper
import cv2,os
from bidi.algorithm import get_display
import sqlite3
from moviepy import editor  
#import moviepy.editor as mp
#2-110-153
#2-54-254-261
#3-45
#4-34-36-85-58
#9-129
#11-7
#17-23-70
#24-35
#25-74
#34-22
#35-27-28-29
#39-53
#42-40
#49-6-11:12:13
#59-24

surah =34 #input("Sure No: ")
b=22 #input("Ayeh No: ")
#2-180-115-183-159-179
#17-111
#68-51
#33-33
#4-59
#3-103
#5-114



video_dim = (2160, 3840)
fps = 100
duration = 3.0
start_center = (0.4, 0.6)
end_center = (0.5, 0.5)
start_scale = 0.7
end_scale = 1.0
frames = []
tim=0
def getaudio(sure:int,ayah:int):
    nam=sure
    if(len(str(sure))==1):
        nam="00"+str(sure)
    if(len(str(sure))==2):
        nam="0"+str(sure)
    
    if(len(str(ayah))==1):
        nam=nam+"00"+str(ayah)
    if(len(str(ayah))==2):
        nam=nam+"0"+str(ayah)
    if(len(str(ayah))==3):
        nam=nam+""+str(ayah)

    return "F:\\qu\\sh_ayeh\\"+str(nam)+".mp3"

def get_wrapped_text(text: str, font: ImageFont.ImageFont,
                     line_length: int):
        lines = ['']
        for word in text.split():
            line = f'{lines[-1]} {word}'.strip()
            if font.getlength(line) <= line_length:
                lines[-1] = line
            else:
                lines.append(word)
        return '\n'.join(lines)
def addframe(aye:int , sure:int,lang:str):
    audio = editor.AudioFileClip(getaudio(sure,aye))
    tim = audio.duration
    frames=[]
    num_frames = int((fps * (tim))/1000)


    img = cv2.imread('F:\\qu\\img\\ayeh\\'+lang+'_'+str(sure)+'_'+str(aye)+'.jpg', cv2.IMREAD_COLOR)
    for alpha in np.linspace(0, 1, num_frames):
        frames.append(img)

    vidwriter = cv2.VideoWriter("F:\\qu\\videoAyah\\"+lang+"_"+str(sure)+"-"+str(aye)+".mp4", cv2.VideoWriter_fourcc(*"mp4v"), fps, video_dim)
    for frame in frames:
        vidwriter.write(frame)
    vidwriter.release()

    video = editor.VideoFileClip("F:\\qu\\videoAyah\\"+lang+"_"+str(sure)+"-"+str(aye)+".mp4") 
    final_video = video.set_audio(audio) 
    final_video.write_videofile(fps=10, codec="libx264", filename="F:\\qu\\videoAyah\\"+lang+"_"+str(sure)+"-"+str(aye)+"_.mp4") 
    video.close()
    saudio.close() 
    os.remove("F:\\qu\\videoAyah\\"+lang+"_"+str(sure)+"-"+str(aye)+".mp4")


def saveimg(tra:str,lang:str,aye:int,sou:int,st:str):
    font_size=180
    bg_img = Image.open("F:\\qu\\img\\bg.png")
    #fg_img = Image.open("F:\\qu\\img\\000_images\\"+str(sou)+"_"+str(aye)+".png").convert("RGBA")
    myimg = bg_img.copy()
    #fgi = fg_img.copy()
    #fg_img.putalpha(240) 
    xa,ya = bg_img.size
   # x, y = fg_img.size

    #if(x>2000):
    #    fg_img = fg_img.resize((int(fg_img.size[0]/1.5),int(fg_img.size[1]/1.5)), 0) 
    #    x, y = fg_img.size

    #xk=(xa-x)//2
    #font_size=font_size+20

    if(lang=="ru"):
        font_size=font_size-105
    if(lang=="es"):
        font_size=font_size-20
    if(lang=="ar"):
        font_size=font_size-50
    if(lang=="en"):
        font_size=font_size-48
    if(lang=="pt"):
        font_size=font_size-58
    if(lang=="fr"):
        font_size=font_size-50
    if(lang=="fa"):
        font_size=font_size+50
    if(lang=="ur"):
        font_size=font_size-20
    #myimg.paste(fg_img,(xk,50, x+xk, y+50),mask=fg_img)
    font = ImageFont.truetype("F:\\qu\\BZarBd.ttf", font_size)
   
    if(lang!="fa"):
        #font_size=font_size+20
        font=ImageFont.truetype("F:\\qu\\arial.ttf", font_size+55)
    if(lang=="hi" or lang=="es" or lang=="zh"):
        font=ImageFont.truetype("F:\\qu\\Arial-Unicode-Regular.ttf", font_size-10)
   
    if(lang=="ur"):
        font_size=font_size+30
        font=ImageFont.truetype("F:\\qu\\Gandhara Suls Regular.ttf", font_size-35)
    draw = ImageDraw.Draw(myimg)
    if(lang=="fa"or lang=="ar" or lang=="ur"):
        draw.text((130,250),get_wrapped_text(tra,font,1900)+st,(255,255,255),font=font, stroke_width=6,spacing=43,language=lang,stroke_fill=(0,0,0),direction='rtl',align="center" )
    else:
        draw.text((130,250),get_wrapped_text(tra,font,1900)+st,(255,255,255),font=font, stroke_width=6,spacing=43,stroke_fill=(0,0,0),direction='ltr',align="center" )
    #draw.text((210,3200),get_wrapped_text(fatra,font,1550),(255,255,255),font=font, stroke_width=6,spacing=30,stroke_fill=(0,0,0),direction='rtl',align="center" )
    #print(xk)
    myimg.save('F:\\qu\\img\\ayeh\\'+lang+'_'+str(sou)+'_'+str(aye)+'.jpg')
    #myimg.show()

#def videowriter(sur:int,aye:int,lang:str):
def wt(s:str,sure:int,aye:int,lang:str):
    f = open("F:\\qu\\videoAyah\\"+lang+"_"+str(sure)+"-"+str(aye)+".txt", "w")
    f.write(s)
    f.close()    


fatra=''
entra=''


saudio=editor.AudioFileClip(getaudio(surah,b))

#for b in ayah:

con = sqlite3.connect("F:\\qu\\DB\\fa.gharaati.db")
cur = con.cursor()
for row in cur.execute('SELECT * FROM verses where sura='+str(surah)+'  and ayah= '+str(b)+' ;'):
    stext=["","الفاتحة","البقرة","آل عمران","النساء","المائدة","اﻷنعام","اﻷعراف","اﻷنفال","التوبة","يونس","هود","يوسف","الرعد","إبراهيم","الحجر","النحل","اﻹسراء","الكهف","مريم","طه","اﻷنبياء","الحج","المؤمنون","النور","الفرقان","الشعراء","النمل","القصص","العنكبوت","الروم","لقمان","السجدة","اﻷحزاب","سبأ","فاطر","يس","الصافات","ص","الزمر","غافر","فصلت","الشورى","الزخرف","الدخان","الجاثية","اﻷحقاف","محمد","الفتح","الحجرات","ق","الذاريات","الطور","النجم","القمر","الرحمن","الواقعة","الحديد","المجادلة","الحشر","الممتحنة","الصف","الجمعة","المنافقون","التغابن","الطلاق","التحريم","الملك","القلم","الحاقة","المعارج","نوح","الجن","المزمل","المدثر","القيامة","اﻹنسان","المرسلات","النبأ","النازعات","عبس","التكوير","الانفطار","المطففين","الانشقاق","البروج","الطارق","اﻷعلى","الغاشية","الفجر","البلد","الشمس","الليل","الضحى","الشرح","التين","العلق","القدر","البينة","الزلزلة","العاديات","القارعة","التكاثر","العصر","الهمزة","الفيل","قريش","الماعون","الكوثر","الكافرون","النصر","المسد","اﻹخلاص","الفلق","الناس"]
    st = "\n#قرآن کریم\n سوره مبارکه "+stext[surah]+"\n آیه "+str(b)
    wt("#قران_كريم #قرآن #سبک_زندگی  #سبک_زندگی_سالم #آیات_قرآن\n"+row[2]+st,surah,b,"fa")
    saveimg(row[2],"fa",b,surah,st)
    addframe(b,surah,"fa")

con.close()

con = sqlite3.connect("F:\\qu\\DB\\quran.en.yusufali.db")
cur = con.cursor()
for row in cur.execute('SELECT * FROM verses where sura='+str(surah)+'  and ayah= '+str(b)+'  ;'):
    stext=["","Al-Fātihah","Al-Baqarah","Āli-ʿImrān","An-Nisāʾ","Al-Māʾidah","Al-Anʿām","Al-Aʿrāf","Al-Anfāl","At-Tawbah","Yūnus","Hūd","Yūsuf","Ar-Raʿd","Ibrāhīm","Al-Ḥijr","An-Naḥl","Al-Isrāʾ","Al-Kahf","Maryam","Ṭā-Hā","Al-Anbiyāʾ","Al-Ḥajj","Al-Muʾminūn","An-Nūr","Al-Furqān","Ash-Shuʿarāʾ","An-Naml","Al-Qaṣaṣ","Al-ʿAnkabūt","Ar-Rūm","Luqmān","As-Sajdah","Al-Aḥzāb","Sabaʾ","Fāṭir","Yā-Sīn","Aṣ-Ṣāffāt","Ṣād","Az-Zumar","Ghāfir","Fuṣṣilat","Ash-Shūrā","Az-Zukhruf","Ad-Dukhān","Al-Jāthiyah","Al-Aḥqāf","Muḥammad","Al-Fatḥ","Al-Ḥujurāt","Qāf","Adh-Dhāriyāt","Aṭ-Ṭūr","An-Najm","Al-Qamar","Ar-Raḥmān","Al-Wāqiʿah","Al-Ḥadīd","Al-Mujādilah","Al-Ḥashr","Al-Mumtaḥanah","Aṣ-Ṣaff","Al-Jumuʿah","Al-Munāfiqūn","At-Taghābun","Aṭ-Ṭalāq","At-Taḥrīm","Al-Mulk","Al-Qalam","Al-Ḥāqqah","Al-Maʿārij","Nūḥ","Al-Jinn","Al-Muzzammil","Al-Muddaththir","Al-Qiyāmah","Al-Insān","Al-Mursalāt","An-Nabaʾ","An-Nāziʿāt","ʿAbasa","At-Takwīr","Al-Infiṭār","Al-Muṭaffifīn","Al-Inshiqāq","Al-Burūj","Aṭ-Ṭāriq","Al-Aʿlā","Al-Ghāshiyah","Al-Fajr","Al-Balad","Ash-Shams","Al-Layl","Aḍ-Ḍuḥā","Ash-Sharḥ","At-Tīn","Al-ʿAlaq","Al-Qadr","Al-Bayyinah","Az-Zalzalah","Al-ʿĀdiyāt","Al-Qāriʿah","At-Takāthur","Al-ʿAṣr","Al-Humazah","Al-Fīl","Quraysh","Al-Māʿūn","Al-Kawthar","Al-Kāfirūn","An-Naṣr","Al-Masad","Al-Ikhlāṣ","Al-Falaq","An-Nās"]
    st = "\n#Quran \n Sura "+stext[surah]+"\n Ayeh "+str(b)
    wt("#quran #quran_english_translation #lifestyle \n"+row[2]+st,surah,b,"en")
    saveimg(row[2],"en",b,surah,st)
    addframe(b,surah,"en")
con.close()

#Arabic
con = sqlite3.connect("F:\\qu\\DB\\quran.ar.muyassar.db")
cur = con.cursor()
for row in cur.execute('SELECT * FROM verses where sura='+str(surah)+'  and ayah= '+str(b)+'  ;'):
    stext=["","الفَاتِحَةِ","البَقَرَةِ","آلِ عِمۡرَانَ","النِّسَاءِ","المَائـِدَةِ","الأَنۡعَامِ","الأَعۡرَافِ","الأَنفَالِ","التَّوۡبَةِ","يُونُسَ","هُودٍ","يُوسُفَ","الرَّعۡدِ","إِبۡرَاهِيمَ","الحِجۡرِ","النَّحۡلِ","الإِسۡرَاءِ","الكَهۡفِ","مَرۡيَمَ","طه","الأَنبِيَاءِ","الحَجِّ","المُؤۡمِنُونَ","النُّورِ","الفُرۡقَانِ","الشُّعَرَاءِ","النَّمۡلِ","القَصَصِ","العَنكَبُوتِ","الرُّومِ","لُقۡمَانَ","السَّجۡدَةِ","الأَحۡزَابِ","سَبَإٍ","فَاطِرٍ","يسٓ","الصَّافَّاتِ","صٓ","الزُّمَرِ","غَافِرٍ","فُصِّلَتۡ","الشُّورَىٰ","الزُّخۡرُفِ","الدُّخَانِ","الجَاثِيَةِ","الأَحۡقَافِ","مُحَمَّدٍ","الفَتۡحِ","الحُجُرَاتِ","قٓ","الذَّارِيَاتِ","الطُّورِ","النَّجۡمِ","القَمَرِ","الرَّحۡمَٰن","الوَاقِعَةِ","الحَدِيدِ","المُجَادلَةِ","الحَشۡرِ","المُمۡتَحنَةِ","الصَّفِّ","الجُمُعَةِ","المُنَافِقُونَ","التَّغَابُنِ","الطَّلَاقِ","التَّحۡرِيمِ","المُلۡكِ","القَلَمِ","الحَاقَّةِ","المَعَارِجِ","نُوحٍ","الجِنِّ","المُزَّمِّلِ","المُدَّثِّرِ","القِيَامَةِ","الإِنسَانِ","المُرۡسَلَاتِ","النَّبَإِ","النَّازِعَاتِ","عَبَسَ","التَّكۡوِيرِ","الانفِطَارِ","المُطَفِّفِينَ","الانشِقَاقِ","البُرُوجِ","الطَّارِقِ","الأَعۡلَىٰ","الغَاشِيَةِ","الفَجۡرِ","البَلَدِ","الشَّمۡسِ","اللَّيۡلِ","الضُّحَىٰ","الشَّرۡحِ","التِّينِ","العَلَقِ","القَدۡرِ","البَيِّنَةِ","الزَّلۡزَلَةِ","العَادِيَاتِ","القَارِعَةِ","التَّكَاثُرِ","العَصۡرِ","الهُمَزَةِ","الفِيلِ","قُرَيۡشٍ","المَاعُونِ","الكَوۡثَرِ","الكَافِرُونَ","النَّصۡرِ","المَسَدِ","الإِخۡلَاصِ","الفَلَقِ","النَّاسِ"]
    st = "\n#القرآن الکریم  \nسوره "+stext[surah]+"\n آیه "+str(b)
    wt("#قران_كريم #قرآن #نمط_حیاة #حیاة_صحی #آیات_القرآنیه \n"+row[2]+st,surah,b,"ar")
    saveimg(row[2],"ar",b,surah,st)
    addframe(b,surah,"ar")
con.close()

#hindi
con = sqlite3.connect("F:\\qu\\DB\\quran.hi.db")
cur = con.cursor()
for row in cur.execute('SELECT * FROM verses where sura='+str(surah)+'  and ayah= '+str(b)+'  ;'):
    stext=["","अल-फ़ातिहा","अल-बक़रा","आले-इमरान","अन-निसा","अल-माइदा","अल-अनआम","अल-आराफ़","अल-अनफ़ाल","अत-तौबा","यूनुस","हूद","यूसुफ़","अर-रअद","इबराहीम","अल-हिज्र","अल-नहल","अल-इसरा","अल-कहफ़","मरयम","ता-हा","अल-अंबिया","अल-हज","अल-मोमिनून","अन-नूर","अल-फ़ुरक़ान","अश-शुअरा","अन-नम्ल","अल-क़सस","अल-अनकबूत","अर-रूम","लु‌क़मान","अस-सजदा","अल-अहज़ाब","सबा","अल-फ़ातिर","या.सीन","अस-साफ़्फ़ात","साद","अज़-ज़ुमर","अल-मोमिन","हा.मीम","अश-शूरा","अज़-ज़ुख़रुफ़","अद-दुख़ान","अल-जासिया","अल-अहक़ाफ़","मुहम्मद","अल-फ़तह","अल-हुजुरात","क़ाफ़","अज़-ज़ारीयात","अत-तूर","अन-नज्म","अल-क़मर","अर-रहमान","अल-वाक़िआ","अल-हदीद","अल-मुजादला","अल-हश्र","अल-मुमतहिना","अस-सफ़्फ़","अल-जुमा","अल-मुनाफ़िक़ून","अत-तग़ाबुन","अत-तलाक़","अत-तहरीम","अल-मुल्क","अल-क़लम","अल-हाक़्क़ा","अल-मआरिज","नूह","अल-जिन्न","अल-मुज़्ज़म्मिल","अल-मुद्दस्सिर","अल-क़ियामह","अद-दहर","अल-मुरसलात","अन-नबा","अन-नाज़िआत","अ.ब.स","अत-तक्वीर","अल-इनफ़ितार","अल-मुतफ़्फ़िफ़ीन","अल-इनशिक़ाक़","अल-बुरूज","अत-तारिक़","अल-आला","अल-ग़ाशिया","अल-फज़्र","अल-बलद","अश-शम्स","अल-लैल","अज़-ज़ुहा","अल-इनशिराह","अत-तीन","अल-अलक़","अल-क़द्र","अल-बय्यिनह","अज़-ज़िलज़ाल","अल-आदियात","अल-क़ारियह","अत-तकासुर","अल-अस्र","अल-हु-मज़ह","अल-फ़ील","अल-क़ुरैश","अल-माऊन","अल-कौसर","अल-काफ़िरून","अन-नस्र","अल-लहब","अल-इख़लास","अल-फ़लक़","अन-नास"]
    st = "\n#Quran \n Sura "+stext[surah]+"\n Ayeh "+str(b)
    wt(row[2]+st,surah,b,"hi")
    saveimg("#कुरान #जीवन_शैली #स्वस्थ जीवन शैली \n"+row[2],"hi",b,surah,st)
    addframe(b,surah,"hi")
con.close()
    #ES
con = sqlite3.connect("F:\\qu\\DB\\quran.es.garcia.db")
cur = con.cursor()
for row in cur.execute('SELECT * FROM verses where sura='+str(surah)+'  and ayah= '+str(b)+'  ;'):
    stext=["","El Inicio","La Vaca","La Familia De ‘imrán","La Mujer","La Mesa Servida","Los Ganados","Los Lugares Elevados","Los Botines","El Arrepentimiento","Jonás","Hud","José","El Trueno","Abraham","Al Hiyr","Las Abejas","El Viaje Nocturno","La Caverna","María","Ta’ Ha’","Los Profetas","La Peregrinación","Los Creyentes","La Luz","El Criterio","Los Poetas","Las Hormigas","Los Relatos","La Araña","Los Bizantinos","Luqmán","La Prosternación","Los Aliados","Saba","El Originador","Iá’ Sín","Los Ordenados En Filas","Sad","Los Grupos","El Perdonador","La Descripción Detallada","La Consulta","Los Adornos","El Humo","La Arrodillada","Las Dunas","Mujámmad","La Victoria","Las Moradas","Qaf","Los Vientos","El Monte","La Estrella","La Luna","El Compasivo","El Suceso","El Hierro","La Que Reclama","El Encuentro","La Comprobación","Las Filas","El Viernes","Los Hipócritas","El Día Del Desengaño","El Divorcio","La Prohibición","El Reino","La Pluma","La Exposición De La Verdad","Las Vías De Ascensión","Noé","Los Yinn","El Arropado","El Envuelto En Un Manto","La Resurrección","El Ser Humano","Los Que Son Enviados","La Noticia","Los Ángeles Arrancadores","El Ceño","El Arrollamiento","La Ruptura","Los Tramposos","El Resquebrajamiento","Las Grandes Constelaciones","El Astro Nocturno","El Altísimo","El Día Que Todo Lo Alcanza","La Aurora","La Ciudad","El Sol","La Noche","El Resplandor Matinal","El Sosiego","La Higuera","La Célula Embrionaria","La Predestinación","La Evidencia Clara","El Terremoto","Los Corceles","El Evento Repentino","El Afán De Tener Más Y Más","El Tiempo","El Difamador","El Elefante","La Tribu De Quraish","La Ayuda Mínima","La Abundancia","Los Incrédulos","El Socorro","Las Fibras De Palmera","El Monoteísmo Puro","El Amanecer","Los Seres Humanos"]
    st = "\n#Quran \n Sura "+stext[surah]+"\n Ayeh "+str(b)
    wt("#Corán #estilo_de_vida #estilo_de_vida_saludable #versos_del_Corán \n"+row[2]+st,surah,b,"es")
    saveimg(row[2],"es",b,surah,st)
    addframe(b,surah,"es")
con.close()

con = sqlite3.connect("F:\\qu\\DB\\quran.pt.db")
cur = con.cursor()
for row in cur.execute('SELECT * FROM verses where sura='+str(surah)+'  and ayah= '+str(b)+'  ;'):
    stext=["","Al-Fatiha","Al-Baqara","Aal-i-Imran","An-Nisa","Al-Ma'ida","Al-An'am","Al-A'raf","Al-Anfal","At-Tawba","Yunus","Hud","Yusuf","Ar-Ra'd","Ibrahim","Al-Hijr","An-Nahl","Al-Isra","Al-Kahf","Maryam","Ta-Ha","Al-Anbiya","Al-Hajj","Al-Mu'minun","An-Nur","Al-Furqan","Ash-Shu'ara","An-Naml","Al-Qasas","Al-Ankabut","Ar-Rum","Luqman","As-Sajda","Al-Ahzab","Saba","Fatir","Ya-Sin","As-Saffat","Sad","Az-Zumar","Ghafir","Fussilat","Ash-Shura","Az-Zukhruf","Ad-Dukhan","Al-Jathiya","Al-Ahqaf","Muhammad","Al-Fath","Al-Hujurat","Qaf","Adh-Dhariyat","At-Tur","An-Najm","Al-Qamar","Ar-Rahman","Al-Waqi'a","Al-Hadid","Al-Mujadila","Al-Hashr","Al-Mumtahina","As-Saff","Al-Jumu'a","Al-Munafiqun","At-Taghabun","At-Talaq","At-Tahrim","Al-Mulk","Al-Qalam","Al-Haqqa","Al-Ma'arij","Nuh","Al-Jinn","Al-Muzzammil","Al-Muddathir","Al-Qiyama","Al-Insan","Al-Mursalat","An-Naba","An-Nazi\'at","Abasa","At-Takwir","Al-Infitar","Al-Mutaffifin","Al-Inshiqaq","Al-Buruj","At-Tariq","Al-A\'la","Al-Ghashiya","Al-Fajr","Al-Balad","Ash-Shams","Al-Lail","Ad-Dhuha","Ash-Sharh","At-Tin","Al-Alaq","Al-Qadr","Al-Bayyina","Az-Zalzala","Al-Adiyat","Al-Qari\'a","At-Takathur","Al-Asr","Al-Humaza","Al-Fil","Quraysh","Al-Ma\'un","Al-Kawthar","Al-Kafirun","An-Nasr","Al-Masad","Al-Ikhlas","Al-Falaq","An-Nas"]
    st = "\n#Quran \n Sura "+stext[surah]+"\n Ayeh "+str(b)
    wt("#estilo_de_vida #Alcorão \n"+row[2]+st,surah,b,"pt")
    saveimg(row[2],"pt",b,surah,st)
    addframe(b,surah,"pt")
con.close()

#Urdu
con = sqlite3.connect("F:\\qu\\DB\\quran.urdu.maududi.db")
cur = con.cursor()
for row in cur.execute('SELECT * FROM verses where sura='+str(surah)+'  and ayah= '+str(b)+'  ;'):
    stext=["", "فاتحہ  ", " بقرہ  ", " آل عمران  ", " نساء  ", " مائدہ  ", " انعام  ", " اعراف  ", " انفال  ", " توبہ  ", " یونس  ", " ھود  ", " یوسف  ", " رعد  ", " ابراہیم  ", " حِجر  ", " نحل  ", " اِسراء  ", " کہف  ", " مریم  ", " طٰہ  ", " انبیاء  ", " حج  ", " مؤمنون  ", " نور  ", " فرقان  ", " شعراء  ", " نمل  ", " قصص  ", " عنکبوت  ", " روم  ", " لقمان  ", " سجدہ  ", " احزاب  ", " سبأ  ", " فاطر  ", " یٰس  ", " صافات  ", " صٓ  ", " زُمر  ", " غافر  ", " فُصّلت  ", " شوریٰ  ", " زُخرُف  ", " سورہ دُخان  ", " جاثیہ  ", " احقاف  ", " محمد  ", " فتح  ", " حُجرات  ", " قٓ  ", " ذاریات  ", " طور  ", " نجم  ", " قمر  ", " رحمٰن  ", " واقعہ  ", " حدید  ", " مجادلہ  ", " حشر  ", " مُمْتحنہ  ", " صف  ", " جمعہ  ", " منافقون  ", " تغابن  ", " طلاق  ", " تحریم  ", " مُلک  ", " قلم  ", " حاقہ  ", " معارج  ", " نوح  ", " جِن  ", " مُزّمّل  ", " مُدثِّر  ", " قیامہ  ", " اِنسان  ", " مُرسلات  ", " نبأ  ", " نازعات  ", " عبَسْ  ", " تکویر  ", " اِنفطار  ", " مُطفّفین  ", " انشقاق  ", " بُروج  ", " طارق  ", " أعلی  ", " غاشیہ  ", " فجر  ", " بَلَد  ", " شمس  ", " لیل  ", " ضحٰی  ", " شرح  ", " تین  ", " علَق  ", " قَدر  ", " بیّنہ  ", " زلزلہ  ", " عادیات  ", " قارعہ  ", " تکاثر  ", " عصر  ", " ہُمّزہ  ", " فیل  ", " قریش  ", " ماعون  ", " کوثر  ", " کافرون  ", " نصر  ", " مَسد  ", " اِخلاص  ", " فلق  ", " ناس "]
    st = "\n#قرآن پاک \n  سورہ "+stext[surah]+"\n آیت "+str(b)
    wt("#طرز_زندگی #زندگی #قرآن #قرآن_كريم \n"+row[2]+st,surah,b,"ur")
    saveimg(row[2],"ur",b,surah,st)
    addframe(b,surah,"ur")
con.close()

#rusian
con = sqlite3.connect("F:\\qu\\DB\\quran.ru.muntahab.db")
cur = con.cursor()
for row in cur.execute('SELECT * FROM verses where sura='+str(surah)+'  and ayah= '+str(b)+'  ;'):
    stext=["", "Аль-Фатиха", " Аль-Бакара", " Аль 'Имран", " Ан-Ниса'", " Аль-Ма'ида", " Аль-Ан'ам", " Аль-А'раф", " Аль-Анфаль", " Ат-Тауба", " Йунус", " Худ", " Йусуф", " Ар-Ра'д", " Ибрахим", " Аль-Хиджр", " Ан-Нахль", " Аль-Исра'", " Аль-Кахф", " Марьям", " Та Ха", " Аль-Анбийа'", " Аль-Хадж", " Аль-Му'минун", " Ан-Нур", " Аль-Фуркан", " Аш-Шу'ара'", " Ан-Намль", " Аль-Касас", " Аль-'Анкабут", " Ар-Рум", " Лукман", " Ас-Саджда", " Аль-Ахзаб", " Саба'", " Фатыр", " Йа Син", " Ас-Саффат", " Сад", " Аз-Зумар", " Гафир", " Фуссылят", " Аш-Шура", " Аз-Зухруф", " Ад-Духан", " Аль-Джасийа", " Аль-Ахкаф", " Мухаммад", " Аль-Фатх", " Аль-Худжурат", " Каф", " Аз-Зарийат", " Ат-Тур", " Ан-Наджм", " Аль-Камар", " Ар-Рахман", " Аль-Ваки'а", " Аль-Хадид", " Аль-Муджадала", " Аль-Хашр", " Аль-Мумтахана", " Ас-Сафф", " Аль-Джуму'а", " Аль-Мунафикун", " Ат-Тагабун", " Ат-Талак", " Ат-Тахрим", " Аль-Мульк", " Аль-Калам", " Аль-Хакка", " Аль-Ма'аридж", " Нух", " Аль-Джинн", " Аль-Муззаммиль", " Аль-Мудассир", " Аль-Кийама", " Аль-Инсан", " Аль-Мурсалят", " Ан-Наба'", " Ан-Нази'ат", " 'Абаса", " Ат-Таквир", " Аль-Инфитар", " Аль-Мутаффифин", " Аль-Иншикак", " Аль-Бурудж", " Ат-Тарик", " Аль-А'ла", " Аль-Гашийа", " Аль-Фаджр", " Аль-Балад", " Аш-Шамс", " Аль-Лайл", " Ад-Духа", " Аш-Шарх", " Ат-Тин", " Аль-Алак", " Аль-Кадр", " Аль-Баййина", " Аз-Залзала", " Аль-Адийат", " Аль-Кари'а", " Ат-Такасур", " Аль-'Аср", " Аль-Хумаза", " Аль-Филь", " Курайш", " Аль-Ма'ун", " Аль-Каусар", " Аль-Кафирун", " Ан-Наср", " Аль-Масад", " Аль-Ихлас", " Аль-Фалак", " Ан-Нас "]
    st = "\n#Коран \n Сура "+stext[surah]+"\n стих "+str(b)
    wt("#Коран #образ_жизни \n"+row[2]+st,surah,b,"ru")
    saveimg(row[2],"ru",b,surah,st)
    addframe(b,surah,"ru")
con.close()

#french
con = sqlite3.connect("F:\\qu\\DB\\quran.fr.db")
cur = con.cursor()
for row in cur.execute('SELECT * FROM verses where sura='+str(surah)+'  and ayah= '+str(b)+'  ;'):
    stext=["","AL-FÃTIHAH","AL-BAQARAH","ÃL-`IMRÃN","AN-NISÃ\'","AL-MÃ-\'IDAH","AL-AN`ÃM","AL-A`RÃF","AL-ANFÃL","AT-TAWBAH","YOUNUS","HOUD","YOUSUF","AR-RA`D","IBRÃHÎM","AL-HIJR","AN-NAHL","AL-ISRÃ\'","AL-KAHF","MARЇAM","TÃ-HÃ","AL-ANBIYÃ\'","AL-HAJJ","AL-MU\'MINOUN","AN-NOUR","AL-FURQÃN","ACH-CHU`ARÃ\'","AN-NAML","AL-QASAS","AL-`ANKABOUT","AR-ROUM","LUQMÃN","AS-SAJDAH","AL-AHZÃB","SABA","FÃTIR","YÃ-SÎN","AS-SÃFFÃT","SÃD","AZ-ZUMAR","GHÃFIR","FUSSILAT","ACH-CHOURÃ","AZ-ZUKHRUF","AD-DUKHÃN","AL-JÃTHIYAH","AL-AHQÃF","MUHAMMAD","AL-FATH","AL-HUJURÃT","QÃF","ADH-DHARIYÃT","AT-TOUR","AN-NAJM","AL-QAMAR","AR-RAHMÃN","AL-WÃQI`AH","AL-HADÎD","AL-MUJÃDALAH","AL-HASHR","AL-MUMTAHANAH","AS-SAFF","AL-JUMUAH","AL-MUNÃFIQOUN","AT-TAGHÃBUN","AT-TALÃQ","AT-TAHRÎM","AL-MULK","AL-QALAM","AL-HÃQQAH","AL-MAÃRIJ","NOUH","AL-JINN","AL-MUZZAMMIL","Al-MUDDATHTHIR","AL-QIYÃMAH","AL-INSÃN","AL-MURSALÃTE","AN-NABA\'","AN-NÃZIÃTE","ABASA","AT-TAKWÎR","AL-INFITÃR","AL-MUTAFFIFÎN","AL-INCHIQÃQ","AL-BUROUJ","AT-TÃRIQ","AL-A`LÃ","AL-GHÃCHIYAH","AL-FAJR","AL-BALAD","ACH-CHAMS","AL-LAЇL","AD-DUHÃ","ACH-CHARH","AT-TÎN","AL-`ALAQ","AL-QADR","AL-BAYYNAH","AZ-ZALZALAH","AL-`ÃDIYÃT","AL-QÃRI`AH","AT-TAKÃTHUR","AL-`ASR","AL-HUMAZAH","AL-FÎL","QURAYCH","AL-MÃ`OUN","AL-KAWTHAR","AL-KÃFIROUN","AN-NASR","AL-MASAD","AL-IKHLÃS","AL-FALAQ","AN-NÃS"]
    st = "\n#Coran \n Sourate "+stext[surah]+"\n verset "+str(b)
    wt("#coran #french #french_coran \n"+row[2]+st,surah,b,"fr")
    saveimg(row[2],"fr",b,surah,st)
    addframe(b,surah,"fr")
con.close()
'''#ZH
con = sqlite3.connect("F:\\qu\\DB\\quran.zh.db")
cur = con.cursor()
for row in cur.execute('SELECT * FROM verses where sura='+str(surah)+'  and ayah= '+str(b)+'  ;'):
    stext=["","Al-Fātihah","Al-Baqarah","Āli-ʿImrān","An-Nisāʾ","Al-Māʾidah","Al-Anʿām","Al-Aʿrāf","Al-Anfāl","At-Tawbah","Yūnus","Hūd","Yūsuf","Ar-Raʿd","Ibrāhīm","Al-Ḥijr","An-Naḥl","Al-Isrāʾ","Al-Kahf","Maryam","Ṭā-Hā","Al-Anbiyāʾ","Al-Ḥajj","Al-Muʾminūn","An-Nūr","Al-Furqān","Ash-Shuʿarāʾ","An-Naml","Al-Qaṣaṣ","Al-ʿAnkabūt","Ar-Rūm","Luqmān","As-Sajdah","Al-Aḥzāb","Sabaʾ","Fāṭir","Yā-Sīn","Aṣ-Ṣāffāt","Ṣād","Az-Zumar","Ghāfir","Fuṣṣilat","Ash-Shūrā","Az-Zukhruf","Ad-Dukhān","Al-Jāthiyah","Al-Aḥqāf","Muḥammad","Al-Fatḥ","Al-Ḥujurāt","Qāf","Adh-Dhāriyāt","Aṭ-Ṭūr","An-Najm","Al-Qamar","Ar-Raḥmān","Al-Wāqiʿah","Al-Ḥadīd","Al-Mujādilah","Al-Ḥashr","Al-Mumtaḥanah","Aṣ-Ṣaff","Al-Jumuʿah","Al-Munāfiqūn","At-Taghābun","Aṭ-Ṭalāq","At-Taḥrīm","Al-Mulk","Al-Qalam","Al-Ḥāqqah","Al-Maʿārij","Nūḥ","Al-Jinn","Al-Muzzammil","Al-Muddaththir","Al-Qiyāmah","Al-Insān","Al-Mursalāt","An-Nabaʾ","An-Nāziʿāt","ʿAbasa","At-Takwīr","Al-Infiṭār","Al-Muṭaffifīn","Al-Inshiqāq","Al-Burūj","Aṭ-Ṭāriq","Al-Aʿlā","Al-Ghāshiyah","Al-Fajr","Al-Balad","Ash-Shams","Al-Layl","Aḍ-Ḍuḥā","Ash-Sharḥ","At-Tīn","Al-ʿAlaq","Al-Qadr","Al-Bayyinah","Az-Zalzalah","Al-ʿĀdiyāt","Al-Qāriʿah","At-Takāthur","Al-ʿAṣr","Al-Humazah","Al-Fīl","Quraysh","Al-Māʿūn","Al-Kawthar","Al-Kāfirūn","An-Naṣr","Al-Masad","Al-Ikhlāṣ","Al-Falaq","An-Nās"]
    st = "\n# Quran - Sura "+stext[surah]+"\n Ayeh "+str(b)
    wt(row[2]+st,surah,b,"zh")
    saveimg(row[2],"zh",b,surah,st)
    addframe(b,surah,"zh")
con.close()'''
    

    #if(b!=ayah[0]):
    #    audio = editor.AudioFileClip(getaudio(surah,b)) 
    #    saudio = saudio+audio
    




