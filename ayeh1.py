import numpy as np

from PIL import Image, ImageFont,ImageDraw
import arabic_reshaper
import cv2,os
from bidi.algorithm import get_display
import sqlite3
from moviepy import editor  
import moviepy.editor as mp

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
    font_size=40
    bg_img = Image.open("F:\\qu\\img\\bg.png")
    fg_img = Image.open("F:\\qu\\img\\000_images\\"+str(sou)+"_"+str(aye)+".png").convert("RGBA")
    myimg = bg_img.copy()
    #fgi = fg_img.copy()
    fg_img.putalpha(240) 
    xa,ya = bg_img.size
    x, y = fg_img.size
    sl = len(entra)
    if(sl>=900):
        font_size=22
    if(sl>=800 and sl<900):
        font_size=30
    if(sl>=700 and sl<800):
        font_size=34
    if(sl>=600 and sl<700):
        font_size=36
    if(sl>=500 and sl<600):
        font_size=38
    if(sl>=400 and sl<500):
        font_size=47
    if(sl>=300 and sl<400):
        font_size=56
    if(sl>=200 and sl<300):
        font_size=65####
    if(sl>=100 and sl<200):
        font_size=85#
    if(sl<100):
        font_size=90

    '''if(y>450):
        if(y>1000):
           fg_img = fg_img.resize((int(fg_img.size[0]/2.2),int(fg_img.size[1]/2.2)), 0) 
        elif (y>800):
            fg_img = fg_img.resize((int(fg_img.size[0]/2),int(fg_img.size[1]/2)), 0) 
        elif (y>600):
            fg_img = fg_img.resize((int(fg_img.size[0]/1.8),int(fg_img.size[1]/1.8)), 0) 
        elif (y>550):
            fg_img = fg_img.resize((int(fg_img.size[0]/1.5),int(fg_img.size[1]/1.5)), 0) 
        
        x, y = fg_img.size'''
    if(x>2000):
        fg_img = fg_img.resize((int(fg_img.size[0]/1.5),int(fg_img.size[1]/1.5)), 0) 
        x, y = fg_img.size

    xk=(xa-x)//2
    font_size=font_size+18
    myimg.paste(fg_img,(xk,50, x+xk, y+50),mask=fg_img)
    font = ImageFont.truetype("F:\\qu\\BZarBd.ttf", font_size)
    if(lang!="fa"):
        font=ImageFont.truetype("F:\\qu\\arial.ttf", font_size)
    if(lang=="hi" or lang=="es" or lang=="zh"):
        font=ImageFont.truetype("F:\\qu\\Arial-Unicode-Regular.ttf", font_size)
    if(lang=="ur"):
        font=ImageFont.truetype("F:\\qu\\Gandhara Suls Regular.ttf", font_size)
    draw = ImageDraw.Draw(myimg)
    if(lang=="fa"or lang=="ar" or lang=="ur"):
        draw.text((130,y+250),get_wrapped_text(tra,font,1900)+st,(255,255,255),font=font, stroke_width=6,spacing=45,language=lang,stroke_fill=(0,0,0),direction='rtl',align="center" )
    else:
        draw.text((130,y+250),get_wrapped_text(tra,font,1900)+st,(255,255,255),font=font, stroke_width=6,spacing=45,stroke_fill=(0,0,0),direction='ltr',align="center" )
    #draw.text((210,3200),get_wrapped_text(fatra,font,1550),(255,255,255),font=font, stroke_width=6,spacing=30,stroke_fill=(0,0,0),direction='rtl',align="center" )
    #print(xk)
    myimg.save('F:\\qu\\img\\ayeh\\'+lang+'_'+str(sou)+'_'+str(aye)+'.jpg')
    #myimg.show()

#def videowriter(sur:int,aye:int,lang:str):
def wt(s:str,sure:int,aye:int,lang:str):
    f = open("F:\\qu\\videoAyah\\"+lang+"_"+str(sure)+"-"+str(aye)+".txt", "w")
    f.write(s)
    f.close()    

surah =59 #input("Sure No: ")
b=24 #input("Ayeh No: ")
fatra=''
entra=''


saudio=editor.AudioFileClip(getaudio(surah,b))

#for b in ayah:

con = sqlite3.connect("F:\\qu\\DB\\fa.gharaati.db")
cur = con.cursor()
for row in cur.execute('SELECT * FROM verses where sura='+str(surah)+'  and ayah= '+str(b)+' ;'):
    stext=["","الفاتحة","البقرة","آل عمران","النساء","المائدة","اﻷنعام","اﻷعراف","اﻷنفال","التوبة","يونس","هود","يوسف","الرعد","إبراهيم","الحجر","النحل","اﻹسراء","الكهف","مريم","طه","اﻷنبياء","الحج","المؤمنون","النور","الفرقان","الشعراء","النمل","القصص","العنكبوت","الروم","لقمان","السجدة","اﻷحزاب","سبأ","فاطر","يس","الصافات","ص","الزمر","غافر","فصلت","الشورى","الزخرف","الدخان","الجاثية","اﻷحقاف","محمد","الفتح","الحجرات","ق","الذاريات","الطور","النجم","القمر","الرحمن","الواقعة","الحديد","المجادلة","الحشر","الممتحنة","الصف","الجمعة","المنافقون","التغابن","الطلاق","التحريم","الملك","القلم","الحاقة","المعارج","نوح","الجن","المزمل","المدثر","القيامة","اﻹنسان","المرسلات","النبأ","النازعات","عبس","التكوير","الانفطار","المطففين","الانشقاق","البروج","الطارق","اﻷعلى","الغاشية","الفجر","البلد","الشمس","الليل","الضحى","الشرح","التين","العلق","القدر","البينة","الزلزلة","العاديات","القارعة","التكاثر","العصر","الهمزة","الفيل","قريش","الماعون","الكوثر","الكافرون","النصر","المسد","اﻹخلاص","الفلق","الناس"]
    st = "\n#قرآن کریم- سوره مبارکه "+stext[surah]+" آیه "+str(b)
    wt("#قران_كريم #قرآن #سبک_زندگی  #سبک_زندگی_سالم #آیات_قرآن\n"+row[2]+st,surah,b,"fa")
    saveimg(row[2],"fa",b,surah,st)
    addframe(b,surah,"fa")

con.close()

con = sqlite3.connect("F:\\qu\\DB\\quran.en.yusufali.db")
cur = con.cursor()
for row in cur.execute('SELECT * FROM verses where sura='+str(surah)+'  and ayah= '+str(b)+'  ;'):
    stext=["","Al-Fātihah","Al-Baqarah","Āli-ʿImrān","An-Nisāʾ","Al-Māʾidah","Al-Anʿām","Al-Aʿrāf","Al-Anfāl","At-Tawbah","Yūnus","Hūd","Yūsuf","Ar-Raʿd","Ibrāhīm","Al-Ḥijr","An-Naḥl","Al-Isrāʾ","Al-Kahf","Maryam","Ṭā-Hā","Al-Anbiyāʾ","Al-Ḥajj","Al-Muʾminūn","An-Nūr","Al-Furqān","Ash-Shuʿarāʾ","An-Naml","Al-Qaṣaṣ","Al-ʿAnkabūt","Ar-Rūm","Luqmān","As-Sajdah","Al-Aḥzāb","Sabaʾ","Fāṭir","Yā-Sīn","Aṣ-Ṣāffāt","Ṣād","Az-Zumar","Ghāfir","Fuṣṣilat","Ash-Shūrā","Az-Zukhruf","Ad-Dukhān","Al-Jāthiyah","Al-Aḥqāf","Muḥammad","Al-Fatḥ","Al-Ḥujurāt","Qāf","Adh-Dhāriyāt","Aṭ-Ṭūr","An-Najm","Al-Qamar","Ar-Raḥmān","Al-Wāqiʿah","Al-Ḥadīd","Al-Mujādilah","Al-Ḥashr","Al-Mumtaḥanah","Aṣ-Ṣaff","Al-Jumuʿah","Al-Munāfiqūn","At-Taghābun","Aṭ-Ṭalāq","At-Taḥrīm","Al-Mulk","Al-Qalam","Al-Ḥāqqah","Al-Maʿārij","Nūḥ","Al-Jinn","Al-Muzzammil","Al-Muddaththir","Al-Qiyāmah","Al-Insān","Al-Mursalāt","An-Nabaʾ","An-Nāziʿāt","ʿAbasa","At-Takwīr","Al-Infiṭār","Al-Muṭaffifīn","Al-Inshiqāq","Al-Burūj","Aṭ-Ṭāriq","Al-Aʿlā","Al-Ghāshiyah","Al-Fajr","Al-Balad","Ash-Shams","Al-Layl","Aḍ-Ḍuḥā","Ash-Sharḥ","At-Tīn","Al-ʿAlaq","Al-Qadr","Al-Bayyinah","Az-Zalzalah","Al-ʿĀdiyāt","Al-Qāriʿah","At-Takāthur","Al-ʿAṣr","Al-Humazah","Al-Fīl","Quraysh","Al-Māʿūn","Al-Kawthar","Al-Kāfirūn","An-Naṣr","Al-Masad","Al-Ikhlāṣ","Al-Falaq","An-Nās"]
    st = "\n#Quran - Sura "+stext[surah]+"- Ayeh "+str(b)
    wt("#quran #quran_english_translation #lifestyle \n"+row[2]+st,surah,b,"en")
    saveimg(row[2],"en",b,surah,st)
    addframe(b,surah,"en")
con.close()

#Arabic
con = sqlite3.connect("F:\\qu\\DB\\quran.ar.muyassar.db")
cur = con.cursor()
for row in cur.execute('SELECT * FROM verses where sura='+str(surah)+'  and ayah= '+str(b)+'  ;'):
    stext=["","الفَاتِحَةِ","البَقَرَةِ","آلِ عِمۡرَانَ","النِّسَاءِ","المَائـِدَةِ","الأَنۡعَامِ","الأَعۡرَافِ","الأَنفَالِ","التَّوۡبَةِ","يُونُسَ","هُودٍ","يُوسُفَ","الرَّعۡدِ","إِبۡرَاهِيمَ","الحِجۡرِ","النَّحۡلِ","الإِسۡرَاءِ","الكَهۡفِ","مَرۡيَمَ","طه","الأَنبِيَاءِ","الحَجِّ","المُؤۡمِنُونَ","النُّورِ","الفُرۡقَانِ","الشُّعَرَاءِ","النَّمۡلِ","القَصَصِ","العَنكَبُوتِ","الرُّومِ","لُقۡمَانَ","السَّجۡدَةِ","الأَحۡزَابِ","سَبَإٍ","فَاطِرٍ","يسٓ","الصَّافَّاتِ","صٓ","الزُّمَرِ","غَافِرٍ","فُصِّلَتۡ","الشُّورَىٰ","الزُّخۡرُفِ","الدُّخَانِ","الجَاثِيَةِ","الأَحۡقَافِ","مُحَمَّدٍ","الفَتۡحِ","الحُجُرَاتِ","قٓ","الذَّارِيَاتِ","الطُّورِ","النَّجۡمِ","القَمَرِ","الرَّحۡمَٰن","الوَاقِعَةِ","الحَدِيدِ","المُجَادلَةِ","الحَشۡرِ","المُمۡتَحنَةِ","الصَّفِّ","الجُمُعَةِ","المُنَافِقُونَ","التَّغَابُنِ","الطَّلَاقِ","التَّحۡرِيمِ","المُلۡكِ","القَلَمِ","الحَاقَّةِ","المَعَارِجِ","نُوحٍ","الجِنِّ","المُزَّمِّلِ","المُدَّثِّرِ","القِيَامَةِ","الإِنسَانِ","المُرۡسَلَاتِ","النَّبَإِ","النَّازِعَاتِ","عَبَسَ","التَّكۡوِيرِ","الانفِطَارِ","المُطَفِّفِينَ","الانشِقَاقِ","البُرُوجِ","الطَّارِقِ","الأَعۡلَىٰ","الغَاشِيَةِ","الفَجۡرِ","البَلَدِ","الشَّمۡسِ","اللَّيۡلِ","الضُّحَىٰ","الشَّرۡحِ","التِّينِ","العَلَقِ","القَدۡرِ","البَيِّنَةِ","الزَّلۡزَلَةِ","العَادِيَاتِ","القَارِعَةِ","التَّكَاثُرِ","العَصۡرِ","الهُمَزَةِ","الفِيلِ","قُرَيۡشٍ","المَاعُونِ","الكَوۡثَرِ","الكَافِرُونَ","النَّصۡرِ","المَسَدِ","الإِخۡلَاصِ","الفَلَقِ","النَّاسِ"]
    st = "\n#القرآن الکریم - سوره "+stext[surah]+"- آیه "+str(b)
    wt("#قران_كريم #قرآن #نمط_حیاة #حیاة_صحی #آیات_القرآنیه \n"+row[2]+st,surah,b,"ar")
    saveimg(row[2],"ar",b,surah,st)
    addframe(b,surah,"ar")
con.close()

#hindi
con = sqlite3.connect("F:\\qu\\DB\\quran.hi.db")
cur = con.cursor()
for row in cur.execute('SELECT * FROM verses where sura='+str(surah)+'  and ayah= '+str(b)+'  ;'):
    stext=["","Al-Fātihah","Al-Baqarah","Āli-ʿImrān","An-Nisāʾ","Al-Māʾidah","Al-Anʿām","Al-Aʿrāf","Al-Anfāl","At-Tawbah","Yūnus","Hūd","Yūsuf","Ar-Raʿd","Ibrāhīm","Al-Ḥijr","An-Naḥl","Al-Isrāʾ","Al-Kahf","Maryam","Ṭā-Hā","Al-Anbiyāʾ","Al-Ḥajj","Al-Muʾminūn","An-Nūr","Al-Furqān","Ash-Shuʿarāʾ","An-Naml","Al-Qaṣaṣ","Al-ʿAnkabūt","Ar-Rūm","Luqmān","As-Sajdah","Al-Aḥzāb","Sabaʾ","Fāṭir","Yā-Sīn","Aṣ-Ṣāffāt","Ṣād","Az-Zumar","Ghāfir","Fuṣṣilat","Ash-Shūrā","Az-Zukhruf","Ad-Dukhān","Al-Jāthiyah","Al-Aḥqāf","Muḥammad","Al-Fatḥ","Al-Ḥujurāt","Qāf","Adh-Dhāriyāt","Aṭ-Ṭūr","An-Najm","Al-Qamar","Ar-Raḥmān","Al-Wāqiʿah","Al-Ḥadīd","Al-Mujādilah","Al-Ḥashr","Al-Mumtaḥanah","Aṣ-Ṣaff","Al-Jumuʿah","Al-Munāfiqūn","At-Taghābun","Aṭ-Ṭalāq","At-Taḥrīm","Al-Mulk","Al-Qalam","Al-Ḥāqqah","Al-Maʿārij","Nūḥ","Al-Jinn","Al-Muzzammil","Al-Muddaththir","Al-Qiyāmah","Al-Insān","Al-Mursalāt","An-Nabaʾ","An-Nāziʿāt","ʿAbasa","At-Takwīr","Al-Infiṭār","Al-Muṭaffifīn","Al-Inshiqāq","Al-Burūj","Aṭ-Ṭāriq","Al-Aʿlā","Al-Ghāshiyah","Al-Fajr","Al-Balad","Ash-Shams","Al-Layl","Aḍ-Ḍuḥā","Ash-Sharḥ","At-Tīn","Al-ʿAlaq","Al-Qadr","Al-Bayyinah","Az-Zalzalah","Al-ʿĀdiyāt","Al-Qāriʿah","At-Takāthur","Al-ʿAṣr","Al-Humazah","Al-Fīl","Quraysh","Al-Māʿūn","Al-Kawthar","Al-Kāfirūn","An-Naṣr","Al-Masad","Al-Ikhlāṣ","Al-Falaq","An-Nās"]
    st = "\n#Quran - Sura "+stext[surah]+"- Ayeh "+str(b)
    wt(row[2]+st,surah,b,"hi")
    saveimg("#कुरान #जीवन_शैली #स्वस्थ जीवन शैली \n"+row[2],"hi",b,surah,st)
    addframe(b,surah,"hi")
con.close()
    #ES
con = sqlite3.connect("F:\\qu\\DB\\quran.es.garcia.db")
cur = con.cursor()
for row in cur.execute('SELECT * FROM verses where sura='+str(surah)+'  and ayah= '+str(b)+'  ;'):
    stext=["","Al-Fātihah","Al-Baqarah","Āli-ʿImrān","An-Nisāʾ","Al-Māʾidah","Al-Anʿām","Al-Aʿrāf","Al-Anfāl","At-Tawbah","Yūnus","Hūd","Yūsuf","Ar-Raʿd","Ibrāhīm","Al-Ḥijr","An-Naḥl","Al-Isrāʾ","Al-Kahf","Maryam","Ṭā-Hā","Al-Anbiyāʾ","Al-Ḥajj","Al-Muʾminūn","An-Nūr","Al-Furqān","Ash-Shuʿarāʾ","An-Naml","Al-Qaṣaṣ","Al-ʿAnkabūt","Ar-Rūm","Luqmān","As-Sajdah","Al-Aḥzāb","Sabaʾ","Fāṭir","Yā-Sīn","Aṣ-Ṣāffāt","Ṣād","Az-Zumar","Ghāfir","Fuṣṣilat","Ash-Shūrā","Az-Zukhruf","Ad-Dukhān","Al-Jāthiyah","Al-Aḥqāf","Muḥammad","Al-Fatḥ","Al-Ḥujurāt","Qāf","Adh-Dhāriyāt","Aṭ-Ṭūr","An-Najm","Al-Qamar","Ar-Raḥmān","Al-Wāqiʿah","Al-Ḥadīd","Al-Mujādilah","Al-Ḥashr","Al-Mumtaḥanah","Aṣ-Ṣaff","Al-Jumuʿah","Al-Munāfiqūn","At-Taghābun","Aṭ-Ṭalāq","At-Taḥrīm","Al-Mulk","Al-Qalam","Al-Ḥāqqah","Al-Maʿārij","Nūḥ","Al-Jinn","Al-Muzzammil","Al-Muddaththir","Al-Qiyāmah","Al-Insān","Al-Mursalāt","An-Nabaʾ","An-Nāziʿāt","ʿAbasa","At-Takwīr","Al-Infiṭār","Al-Muṭaffifīn","Al-Inshiqāq","Al-Burūj","Aṭ-Ṭāriq","Al-Aʿlā","Al-Ghāshiyah","Al-Fajr","Al-Balad","Ash-Shams","Al-Layl","Aḍ-Ḍuḥā","Ash-Sharḥ","At-Tīn","Al-ʿAlaq","Al-Qadr","Al-Bayyinah","Az-Zalzalah","Al-ʿĀdiyāt","Al-Qāriʿah","At-Takāthur","Al-ʿAṣr","Al-Humazah","Al-Fīl","Quraysh","Al-Māʿūn","Al-Kawthar","Al-Kāfirūn","An-Naṣr","Al-Masad","Al-Ikhlāṣ","Al-Falaq","An-Nās"]
    st = "\n#Quran - Sura "+stext[surah]+"- Ayeh "+str(b)
    wt("#Corán #estilo_de_vida #estilo_de_vida_saludable #versos_del_Corán \n"+row[2]+st,surah,b,"es")
    saveimg(row[2],"es",b,surah,st)
    addframe(b,surah,"es")
con.close()

con = sqlite3.connect("F:\\qu\\DB\\quran.pt.db")
cur = con.cursor()
for row in cur.execute('SELECT * FROM verses where sura='+str(surah)+'  and ayah= '+str(b)+'  ;'):
    stext=["","Al-Fātihah","Al-Baqarah","Āli-ʿImrān","An-Nisāʾ","Al-Māʾidah","Al-Anʿām","Al-Aʿrāf","Al-Anfāl","At-Tawbah","Yūnus","Hūd","Yūsuf","Ar-Raʿd","Ibrāhīm","Al-Ḥijr","An-Naḥl","Al-Isrāʾ","Al-Kahf","Maryam","Ṭā-Hā","Al-Anbiyāʾ","Al-Ḥajj","Al-Muʾminūn","An-Nūr","Al-Furqān","Ash-Shuʿarāʾ","An-Naml","Al-Qaṣaṣ","Al-ʿAnkabūt","Ar-Rūm","Luqmān","As-Sajdah","Al-Aḥzāb","Sabaʾ","Fāṭir","Yā-Sīn","Aṣ-Ṣāffāt","Ṣād","Az-Zumar","Ghāfir","Fuṣṣilat","Ash-Shūrā","Az-Zukhruf","Ad-Dukhān","Al-Jāthiyah","Al-Aḥqāf","Muḥammad","Al-Fatḥ","Al-Ḥujurāt","Qāf","Adh-Dhāriyāt","Aṭ-Ṭūr","An-Najm","Al-Qamar","Ar-Raḥmān","Al-Wāqiʿah","Al-Ḥadīd","Al-Mujādilah","Al-Ḥashr","Al-Mumtaḥanah","Aṣ-Ṣaff","Al-Jumuʿah","Al-Munāfiqūn","At-Taghābun","Aṭ-Ṭalāq","At-Taḥrīm","Al-Mulk","Al-Qalam","Al-Ḥāqqah","Al-Maʿārij","Nūḥ","Al-Jinn","Al-Muzzammil","Al-Muddaththir","Al-Qiyāmah","Al-Insān","Al-Mursalāt","An-Nabaʾ","An-Nāziʿāt","ʿAbasa","At-Takwīr","Al-Infiṭār","Al-Muṭaffifīn","Al-Inshiqāq","Al-Burūj","Aṭ-Ṭāriq","Al-Aʿlā","Al-Ghāshiyah","Al-Fajr","Al-Balad","Ash-Shams","Al-Layl","Aḍ-Ḍuḥā","Ash-Sharḥ","At-Tīn","Al-ʿAlaq","Al-Qadr","Al-Bayyinah","Az-Zalzalah","Al-ʿĀdiyāt","Al-Qāriʿah","At-Takāthur","Al-ʿAṣr","Al-Humazah","Al-Fīl","Quraysh","Al-Māʿūn","Al-Kawthar","Al-Kāfirūn","An-Naṣr","Al-Masad","Al-Ikhlāṣ","Al-Falaq","An-Nās"]
    st = "\n#Quran - Sura "+stext[surah]+"- Ayeh "+str(b)
    wt("#estilo_de_vida #Alcorão \n"+row[2]+st,surah,b,"pt")
    saveimg(row[2],"pt",b,surah,st)
    addframe(b,surah,"pt")
con.close()

#Urdu
con = sqlite3.connect("F:\\qu\\DB\\quran.urdu.maududi.db")
cur = con.cursor()
for row in cur.execute('SELECT * FROM verses where sura='+str(surah)+'  and ayah= '+str(b)+'  ;'):
    stext=["", "فاتحہ  ", " بقرہ  ", " آل عمران  ", " نساء  ", " مائدہ  ", " انعام  ", " اعراف  ", " انفال  ", " توبہ  ", " یونس  ", " ھود  ", " یوسف  ", " رعد  ", " ابراہیم  ", " حِجر  ", " نحل  ", " اِسراء  ", " کہف  ", " مریم  ", " طٰہ  ", " انبیاء  ", " حج  ", " مؤمنون  ", " نور  ", " فرقان  ", " شعراء  ", " نمل  ", " قصص  ", " عنکبوت  ", " روم  ", " لقمان  ", " سجدہ  ", " احزاب  ", " سبأ  ", " فاطر  ", " یٰس  ", " صافات  ", " صٓ  ", " زُمر  ", " غافر  ", " فُصّلت  ", " شوریٰ  ", " زُخرُف  ", " سورہ دُخان  ", " جاثیہ  ", " احقاف  ", " محمد  ", " فتح  ", " حُجرات  ", " قٓ  ", " ذاریات  ", " طور  ", " نجم  ", " قمر  ", " رحمٰن  ", " واقعہ  ", " حدید  ", " مجادلہ  ", " حشر  ", " مُمْتحنہ  ", " صف  ", " جمعہ  ", " منافقون  ", " تغابن  ", " طلاق  ", " تحریم  ", " مُلک  ", " قلم  ", " حاقہ  ", " معارج  ", " نوح  ", " جِن  ", " مُزّمّل  ", " مُدثِّر  ", " قیامہ  ", " اِنسان  ", " مُرسلات  ", " نبأ  ", " نازعات  ", " عبَسْ  ", " تکویر  ", " اِنفطار  ", " مُطفّفین  ", " انشقاق  ", " بُروج  ", " طارق  ", " أعلی  ", " غاشیہ  ", " فجر  ", " بَلَد  ", " شمس  ", " لیل  ", " ضحٰی  ", " شرح  ", " تین  ", " علَق  ", " قَدر  ", " بیّنہ  ", " زلزلہ  ", " عادیات  ", " قارعہ  ", " تکاثر  ", " عصر  ", " ہُمّزہ  ", " فیل  ", " قریش  ", " ماعون  ", " کوثر  ", " کافرون  ", " نصر  ", " مَسد  ", " اِخلاص  ", " فلق  ", " ناس "]
    st = "\n#قرآن پاک -  سورہ "+stext[surah]+"- آیت "+str(b)
    wt("#طرز_زندگی #زندگی #قرآن #قرآن_كريم \n"+row[2]+st,surah,b,"ur")
    saveimg(row[2],"ur",b,surah,st)
    addframe(b,surah,"ur")
con.close()


#rusian
con = sqlite3.connect("F:\\qu\\DB\\quran.ru.muntahab.db")
cur = con.cursor()
for row in cur.execute('SELECT * FROM verses where sura='+str(surah)+'  and ayah= '+str(b)+'  ;'):
    stext=["", "Аль-Фатиха", " Аль-Бакара", " Аль 'Имран", " Ан-Ниса'", " Аль-Ма'ида", " Аль-Ан'ам", " Аль-А'раф", " Аль-Анфаль", " Ат-Тауба", " Йунус", " Худ", " Йусуф", " Ар-Ра'д", " Ибрахим", " Аль-Хиджр", " Ан-Нахль", " Аль-Исра'", " Аль-Кахф", " Марьям", " Та Ха", " Аль-Анбийа'", " Аль-Хадж", " Аль-Му'минун", " Ан-Нур", " Аль-Фуркан", " Аш-Шу'ара'", " Ан-Намль", " Аль-Касас", " Аль-'Анкабут", " Ар-Рум", " Лукман", " Ас-Саджда", " Аль-Ахзаб", " Саба'", " Фатыр", " Йа Син", " Ас-Саффат", " Сад", " Аз-Зумар", " Гафир", " Фуссылят", " Аш-Шура", " Аз-Зухруф", " Ад-Духан", " Аль-Джасийа", " Аль-Ахкаф", " Мухаммад", " Аль-Фатх", " Аль-Худжурат", " Каф", " Аз-Зарийат", " Ат-Тур", " Ан-Наджм", " Аль-Камар", " Ар-Рахман", " Аль-Ваки'а", " Аль-Хадид", " Аль-Муджадала", " Аль-Хашр", " Аль-Мумтахана", " Ас-Сафф", " Аль-Джуму'а", " Аль-Мунафикун", " Ат-Тагабун", " Ат-Талак", " Ат-Тахрим", " Аль-Мульк", " Аль-Калам", " Аль-Хакка", " Аль-Ма'аридж", " Нух", " Аль-Джинн", " Аль-Муззаммиль", " Аль-Мудассир", " Аль-Кийама", " Аль-Инсан", " Аль-Мурсалят", " Ан-Наба'", " Ан-Нази'ат", " 'Абаса", " Ат-Таквир", " Аль-Инфитар", " Аль-Мутаффифин", " Аль-Иншикак", " Аль-Бурудж", " Ат-Тарик", " Аль-А'ла", " Аль-Гашийа", " Аль-Фаджр", " Аль-Балад", " Аш-Шамс", " Аль-Лайл", " Ад-Духа", " Аш-Шарх", " Ат-Тин", " Аль-Алак", " Аль-Кадр", " Аль-Баййина", " Аз-Залзала", " Аль-Адийат", " Аль-Кари'а", " Ат-Такасур", " Аль-'Аср", " Аль-Хумаза", " Аль-Филь", " Курайш", " Аль-Ма'ун", " Аль-Каусар", " Аль-Кафирун", " Ан-Наср", " Аль-Масад", " Аль-Ихлас", " Аль-Фалак", " Ан-Нас "]
    st = "\n#Коран - Сура "+stext[surah]+"- стих "+str(b)
    wt("#Коран #образ_жизни \n"+row[2]+st,surah,b,"ru")
    saveimg(row[2],"ru",b,surah,st)
    addframe(b,surah,"ru")
con.close()
'''#ZH
con = sqlite3.connect("F:\\qu\\DB\\quran.zh.db")
cur = con.cursor()
for row in cur.execute('SELECT * FROM verses where sura='+str(surah)+'  and ayah= '+str(b)+'  ;'):
    stext=["","Al-Fātihah","Al-Baqarah","Āli-ʿImrān","An-Nisāʾ","Al-Māʾidah","Al-Anʿām","Al-Aʿrāf","Al-Anfāl","At-Tawbah","Yūnus","Hūd","Yūsuf","Ar-Raʿd","Ibrāhīm","Al-Ḥijr","An-Naḥl","Al-Isrāʾ","Al-Kahf","Maryam","Ṭā-Hā","Al-Anbiyāʾ","Al-Ḥajj","Al-Muʾminūn","An-Nūr","Al-Furqān","Ash-Shuʿarāʾ","An-Naml","Al-Qaṣaṣ","Al-ʿAnkabūt","Ar-Rūm","Luqmān","As-Sajdah","Al-Aḥzāb","Sabaʾ","Fāṭir","Yā-Sīn","Aṣ-Ṣāffāt","Ṣād","Az-Zumar","Ghāfir","Fuṣṣilat","Ash-Shūrā","Az-Zukhruf","Ad-Dukhān","Al-Jāthiyah","Al-Aḥqāf","Muḥammad","Al-Fatḥ","Al-Ḥujurāt","Qāf","Adh-Dhāriyāt","Aṭ-Ṭūr","An-Najm","Al-Qamar","Ar-Raḥmān","Al-Wāqiʿah","Al-Ḥadīd","Al-Mujādilah","Al-Ḥashr","Al-Mumtaḥanah","Aṣ-Ṣaff","Al-Jumuʿah","Al-Munāfiqūn","At-Taghābun","Aṭ-Ṭalāq","At-Taḥrīm","Al-Mulk","Al-Qalam","Al-Ḥāqqah","Al-Maʿārij","Nūḥ","Al-Jinn","Al-Muzzammil","Al-Muddaththir","Al-Qiyāmah","Al-Insān","Al-Mursalāt","An-Nabaʾ","An-Nāziʿāt","ʿAbasa","At-Takwīr","Al-Infiṭār","Al-Muṭaffifīn","Al-Inshiqāq","Al-Burūj","Aṭ-Ṭāriq","Al-Aʿlā","Al-Ghāshiyah","Al-Fajr","Al-Balad","Ash-Shams","Al-Layl","Aḍ-Ḍuḥā","Ash-Sharḥ","At-Tīn","Al-ʿAlaq","Al-Qadr","Al-Bayyinah","Az-Zalzalah","Al-ʿĀdiyāt","Al-Qāriʿah","At-Takāthur","Al-ʿAṣr","Al-Humazah","Al-Fīl","Quraysh","Al-Māʿūn","Al-Kawthar","Al-Kāfirūn","An-Naṣr","Al-Masad","Al-Ikhlāṣ","Al-Falaq","An-Nās"]
    st = "\n# Quran - Sura "+stext[surah]+"- Ayeh "+str(b)
    wt(row[2]+st,surah,b,"zh")
    saveimg(row[2],"zh",b,surah,st)
    addframe(b,surah,"zh")
con.close()'''
    

    #if(b!=ayah[0]):
    #    audio = editor.AudioFileClip(getaudio(surah,b)) 
    #    saudio = saudio+audio
    




